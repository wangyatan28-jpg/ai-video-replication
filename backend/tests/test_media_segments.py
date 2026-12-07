from app.media.ffmpeg import build_scene_segments

def test_scene_intervals_are_ordered_and_non_overlapping():
    result = build_scene_segments(10, [3, 7.5, 3, -1, 12])
    assert [(x["start_seconds"], x["end_seconds"]) for x in result] == [(0, 3), (3, 7.5), (7.5, 10)]

def test_empty_duration():
    assert build_scene_segments(0, [1]) == []
