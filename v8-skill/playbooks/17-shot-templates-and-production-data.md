# 17 — Shot Templates & Production Data

## Shot template
```json
{
  "shot_id": "S01_SH010",
  "purpose": "establish_location_and_relationship",
  "shot_size": "wide",
  "angle": "eye_level",
  "subject_ids": ["CHAR_A", "CHAR_B"],
  "attention_targets": {"CHAR_A": "CHAR_B", "CHAR_B": "PROP_01"},
  "camera_move": {"type": "static", "duration_frames": 0},
  "screen_direction": {"CHAR_A": "left_to_right", "CHAR_B": "right_to_left"},
  "start_frame": 0,
  "end_frame": 120,
  "negative_space": "upper_left",
  "bubble_policy": "auto",
  "audio_cues": [],
  "action_beats": [],
  "continuity_dependencies": []
}
```

## Dialogue event template
```json
{
  "dialogue_id": "D001",
  "speaker_id": "CHAR_A",
  "start_frame": 120,
  "end_frame": 174,
  "text": "Approved exact dialogue",
  "delivery": "calm",
  "emotion": "concerned",
  "on_screen_status": "visible",
  "lip_sync_track": "CHAR_A_D001",
  "bubble_policy": "auto"
}
```

## Contact action template
```json
{
  "actor": "CHAR_A",
  "limb": "right_hand",
  "target_object": "PROP_01",
  "contact_point": "handle",
  "approach_path": "screen_space_curve",
  "contact_frame": 210,
  "grip_state": "grip",
  "release_frame": 264
}
```

Use these as illustrative schemas. Adapt to existing canonical project data rather than creating duplicate sources of truth. Replace example IDs and text with project values; never treat sample dialogue as user-approved content.
