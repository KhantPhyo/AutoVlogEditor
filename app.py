import os
import yaml
import uuid
import threading
from flask import Flask, render_template, request, jsonify, send_from_directory, url_for
from werkzeug.utils import secure_filename
from core.editor import VlogEditor

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'output'
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024

# Global job tracker
jobs = {}

def get_config():
    with open('config.yaml', 'r') as f:
        return yaml.safe_load(f)

@app.route('/update_config', methods=['POST'])
def update_config():
    data = request.json
    config = get_config()
    if 'gemini_api_key' in data: config['gemini_api_key'] = data['gemini_api_key']
    with open('config.yaml', 'w') as f: yaml.safe_dump(config, f)
    return jsonify({"status": "Config updated"})

@app.route('/')
def index():
    return render_template('index.html', config=get_config())

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'video' not in request.files: return jsonify({"error": "No file"}), 400
    file = request.files['video']
    job_id = str(uuid.uuid4())
    filename = secure_filename(file.filename)
    input_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{job_id}_{filename}")
    file.save(input_path)

    config = get_config()
    ai_model = request.form.get('ai_model', config.get('default_model', 'gemini-2.5-flash-lite'))
    enable_subtitles = request.form.get('enable_subtitles') == 'on'
    
    editor = VlogEditor(config, model_name=ai_model)
    
    # Pass job_id for preview generation
    segments = editor.analyze(input_path, job_id, enable_subtitles=enable_subtitles)
    
    jobs[job_id] = {
        "input_path": input_path, "filename": filename,
        "segments": segments, "status": "Ready to Render", "progress": 0, "completed": False
    }
    return jsonify({"job_id": job_id, "segments": segments})

@app.route('/render', methods=['POST'])
def render():
    data = request.json
    job_id = data.get('job_id')
    timeline = data.get('timeline')
    if job_id not in jobs: return jsonify({"error": "Job not found"}), 404

    def run_job():
        try:
            config = get_config()
            editor = VlogEditor(config)
            output_filename = f"edited_{job_id}_{jobs[job_id]['filename']}"
            output_path = os.path.join(app.config['OUTPUT_FOLDER'], output_filename)
            
            # Progress Callback for Frontend
            def progress_cb(status_msg, percentage):
                jobs[job_id]['status'] = status_msg
                jobs[job_id]['progress'] = percentage

            editor.edit(jobs[job_id]['input_path'], output_path, timeline, progress_callback=progress_cb)
            
            jobs[job_id]['status'] = "Finished"
            jobs[job_id]['progress'] = 100
            jobs[job_id]['completed'] = True
            jobs[job_id]['output_url'] = f"/output/{output_filename}"
        except Exception as e:
            print(f"Render Error: {e}")
            jobs[job_id]['status'] = f"Error: {str(e)}"
            jobs[job_id]['error'] = True

    thread = threading.Thread(target=run_job)
    thread.start()
    return jsonify({"status": "Rendering started", "job_id": job_id})

@app.route('/status/<job_id>')
def status(job_id):
    if job_id not in jobs: return jsonify({"error": "Job not found"}), 404
    return jsonify({
        "status": jobs[job_id].get('status', 'Processing'),
        "progress": jobs[job_id].get('progress', 0),
        "completed": jobs[job_id].get('completed', False),
        "error": jobs[job_id].get('error', False),
        "output_url": jobs[job_id].get('output_url', '')
    })

@app.route('/output/<filename>')
def download_file(filename):
    return send_from_directory(app.config['OUTPUT_FOLDER'], filename)

if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)
    app.run(debug=True, port=5001)
