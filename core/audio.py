import librosa
import numpy as np

def detect_speech_regions(video_path, threshold=-35, min_len=400, p_start=0.1, p_end=0.2):
    """
    Detect nonsilent parts using librosa.
    threshold: db threshold below top_db (librosa uses positive values for top_db relative to max)
    """
    try:
        # Load audio (extracting from video automatically)
        y, sr = librosa.load(video_path, sr=None)
    except Exception as e:
        print(f"Error loading audio with librosa: {e}")
        return []

    # librosa.effects.split uses top_db. If your threshold is -35dB relative to peak,
    # top_db should be roughly abs(threshold).
    # Default top_db in librosa is 60.
    top_db = abs(threshold) 

    # Returns indices of intervals [start, end]
    # hop_length affects the temporal resolution. 512 is standard.
    intervals = librosa.effects.split(y, top_db=top_db, frame_length=2048, hop_length=512)
    
    # Convert samples to seconds
    raw_regions = []
    for start_sample, end_sample in intervals:
        start_s = start_sample / sr
        end_s = end_sample / sr
        
        # Only keep segments longer than min_len (in s)
        if (end_s - start_s) * 1000 >= min_len:
            raw_regions.append((start_s, end_s))

    # Apply padding and merge overlapping segments
    speech_regions = []
    duration_s = len(y) / sr
    
    for start_s, end_s in raw_regions:
        # Apply padding
        padded_start = max(0, start_s - p_start)
        padded_end = min(duration_s, end_s + p_end)
        
        if speech_regions and padded_start <= speech_regions[-1][1]:
            # Overlap: merge with previous
            speech_regions[-1] = (speech_regions[-1][0], max(padded_end, speech_regions[-1][1]))
        else:
            speech_regions.append((padded_start, padded_end))
            
    return speech_regions
