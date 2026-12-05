#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="${STAGE3_ZIP_OUT:-/home/ubuntu/video-hang-loat-stage3.zip}"
REPORT="$ROOT/reports/stage3-batch20/stage3-batch20-report.json"
MARKDOWN="$ROOT/reports/stage3-batch20/stage3-batch20-report.md"
GD35_REPORT="$ROOT/reports/gd35-integration/qa-report.json"
GD35_MARKDOWN="$ROOT/reports/gd35-integration/qa-report.md"
[[ -s "$REPORT" && -s "$MARKDOWN" ]] || { echo "Chưa có báo cáo QA Stage3 đầy đủ; không tạo ZIP." >&2; exit 2; }
[[ -s "$GD35_REPORT" && -s "$GD35_MARKDOWN" ]] || { echo "Chưa có QA GĐ3.5 đạt và báo cáo Markdown; không tạo ZIP." >&2; exit 2; }
python3 - "$REPORT" <<'PY'
import json, sys
from datetime import datetime
report = json.load(open(sys.argv[1], encoding="utf-8"))
assert report.get("success") == 20 and report.get("failed") == 0, "QA chưa đạt 20/20"
assert report.get("profile", {}).get("width") == 1080 and report.get("profile", {}).get("height") == 1920, "Sai độ phân giải QA"
assert report.get("batch_size") == 10 and report.get("batch_count") == 2, "QA chưa chạy hai batch Chuẩn 10 video"
assert report.get("requested_workers") == 2 and report.get("preset") == "standard", "QA chưa dùng preset Chuẩn 2 luồng"
proof = report.get("early_batch_download", {})
assert proof.get("http_status") == 200 and proof.get("zip_video_count") == 10, "Thiếu bằng chứng tải ZIP đợt 1"
assert proof.get("overall_job_status_at_download") == "running" and proof.get("batch_2_status_at_download") == "queued", "ZIP đợt 1 không được tải trước batch 2"
assert proof.get("completed_before_batch_2_started") is True, "Bằng chứng thứ tự batch không đạt"
ready = datetime.fromisoformat(proof["batch_1_zip_ready_at_utc"].replace("Z", "+00:00"))
downloaded = datetime.fromisoformat(proof["download_finished_at_utc"].replace("Z", "+00:00"))
batch2_started = datetime.fromisoformat(proof["batch_2_started_at_utc"].replace("Z", "+00:00"))
assert ready <= downloaded < batch2_started, "Thứ tự timestamp ZIP-ready/download/batch2 không đạt"
batches = report.get("batches", [])
assert len(batches) == 2 and all(b.get("effective_workers") == 2 and b.get("zip_ready") for b in batches), "Thiếu số liệu/ZIP từng batch"
assert all(b.get("started_at_utc") and b.get("zip_ready_at_utc") for b in batches), "Thiếu timestamp UTC từng batch"
assert batches[0].get("zip_ready_at_utc") == proof.get("batch_1_zip_ready_at_utc"), "Timestamp ZIP batch 1 không nhất quán"
videos = report.get("videos", [])
assert len(videos) == 20, "Thiếu số liệu theo từng video"
methods = report.get("verification_method", {})
assert "loudnorm" in methods.get("loudness_primary", "") and "input_i" in methods.get("loudness_primary", ""), "Thiếu phép đo loudnorm input_i"
assert "two-pass" in methods.get("loudness_rendering", "").lower(), "Thiếu quy trình đo và chuẩn hóa narration loudnorm hai lượt"
assert "ebur128" in methods.get("loudness_cross_check", ""), "Thiếu phép đối chiếu ebur128"
summary = report.get("subtitle_timing", {})
assert all(key in summary for key in ("mean_lufs", "min_lufs", "max_lufs")), "Thiếu trung bình/min/max loudness"
assert -16 <= summary["mean_lufs"] <= -14 and -16 <= summary["min_lufs"] <= summary["max_lufs"] <= -14, "LUFS tổng hợp ngoài dung sai"
for item in videos:
    probe = item.get("ffprobe", {})
    assert probe.get("stream_count") == 2 and probe.get("video_codec") == "h264" and probe.get("audio_codec") == "aac", item
    assert probe.get("width") == 1080 and probe.get("height") == 1920, item
    assert -16 <= probe.get("integrated_lufs", -99) <= -14, item
    assert "loudnorm" in probe.get("loudness_method", ""), item
    assert probe.get("loudnorm_measurement", {}).get("input_i") is not None, item
    assert probe.get("ebur128_integrated_lufs") is not None, item
    assert 1 <= item.get("loudnorm_application_passes", 0) <= 2, item
    assert abs(float(probe["integrated_lufs"]) - float(probe["ebur128_integrated_lufs"])) <= 1.0, item
    assert item.get("subtitle_method") == "whisper.cpp", item
    assert item.get("tts_script_matches_csv") is True, item
    assert item.get("max_absolute_boundary_drift_ms", 999) <= 5.01, item
ui = report.get("ui_business_checklist", [])
assert len(ui) >= 9 and all(item.get("passed") is True for item in ui), "Checklist UI business chưa đạt đầy đủ"
PY
python3 - "$GD35_REPORT" "$ROOT/reports/gd35-integration/api-check.json" "$ROOT/reports/gd35-integration/smoke-audit.json" "$ROOT/reports/gd35-integration/ui-evidence/browser-observations.json" <<'PY'
import json, sys
qa, api, smoke, browser = [json.load(open(path, encoding="utf-8")) for path in sys.argv[1:]]
assert qa.get("status") == "PASS" and qa.get("ready_for_packaging") is True, "QA GĐ3.5 chưa PASS"
counts = api.get("counts", {})
assert api.get("http_status") == 200 and api.get("qa_status") == "PASS", "API QA chưa PASS"
assert (counts.get("groups"), counts.get("prompts"), counts.get("skills"), counts.get("source_occurrences"), counts.get("unique_sources")) == (16, 85, 18, 55, 54), "Số lượng thư viện/nguồn sai"
assert api.get("groups_all_pass") and api.get("prompt_ids_unique") and api.get("skill_ids_unique"), "ID/trạng thái QA thư viện sai"
assert qa.get("regression_and_static_checks", {}).get("tests_passed") == 12 and qa["regression_and_static_checks"].get("tests_failed") == 0, "Regression GĐ3.5 chưa đủ 12/12"
assert smoke.get("status") == "PASS", "Smoke render chưa PASS"
profile = smoke.get("profile", {})
assert (profile.get("width"), profile.get("height"), profile.get("video_codec"), profile.get("audio_codec"), profile.get("stream_count")) == (1080, 1920, "h264", "aac", 2), "Profile/codec smoke không đạt"
lufs = float(smoke.get("ffprobe_loudness", {}).get("integrated_lufs", -99))
assert -16 <= lufs <= -14, "LUFS smoke ngoài dải"
timing = smoke.get("whisper", {})
assert timing.get("provider") == "whisper.cpp" and timing.get("word_count") == timing.get("ass_event_count") > 0, "Whisper/ASS cue không khớp"
assert float(timing.get("max_absolute_boundary_drift_ms", 999)) <= 5.01, "Sai số ASS/Whisper vượt giới hạn"
voice = smoke.get("voiceover_source", {})
assert voice.get("tts_matches_script_from_csv") and voice.get("prompt_is_not_voiceover"), "TTS/prompt editor bị lẫn"
assert qa.get("preservation", {}).get("values_match_inherited_baseline") is True, "Hash Stage2 không đúng baseline"
observations = browser.get("checklist", [])
assert len(observations) == 8 and all(item.get("passed") is True for item in observations), "Chromium checklist GĐ3.5 chưa đủ 8/8"
assert not browser.get("javascript_exceptions") and not browser.get("console_errors"), "Chromium có lỗi JavaScript/console"
for name, viewport in browser.get("viewports", {}).items():
    assert viewport.get("scrollWidth") <= viewport.get("clientWidth") and not viewport.get("overflow_elements"), f"Viewport tràn ngang: {name}"
assert browser.get("credits", {}).get("source_table_rows") == 54, "Trang credits không đủ 54 nguồn"
PY
for evidence in \
  "$ROOT/reports/stage3-batch20/ui-evidence/browser-observations.json" \
  "$ROOT/reports/stage3-batch20/ui-evidence/studio-desktop.png" \
  "$ROOT/reports/stage3-batch20/ui-evidence/studio-mobile.png" \
  "$ROOT/reports/stage3-batch20/ui-evidence/preview-telegram-mobile.png" \
  "$ROOT/reports/stage3-batch20/ui-evidence/credits-desktop.png" \
  "$ROOT/reports/stage3-batch20/ui-evidence/credits-mobile.png" \
  "$ROOT/reports/gd35-integration/qa-report.json" \
  "$ROOT/reports/gd35-integration/qa-report.md" \
  "$ROOT/reports/gd35-integration/api-check.json" \
  "$ROOT/reports/gd35-integration/smoke-audit.json" \
  "$ROOT/reports/gd35-integration/smoke-ffprobe.json" \
  "$ROOT/reports/gd35-integration/ui-evidence/browser-observations.json" \
  "$ROOT/reports/gd35-integration/ui-evidence/studio-library-desktop.png" \
  "$ROOT/reports/gd35-integration/ui-evidence/library-loading-desktop.png" \
  "$ROOT/reports/gd35-integration/ui-evidence/library-empty-desktop.png" \
  "$ROOT/reports/gd35-integration/ui-evidence/library-error-desktop.png" \
  "$ROOT/reports/gd35-integration/ui-evidence/library-prompt-detail-desktop.png" \
  "$ROOT/reports/gd35-integration/ui-evidence/library-special-details-desktop.png" \
  "$ROOT/reports/gd35-integration/ui-evidence/studio-library-mobile-320.png" \
  "$ROOT/reports/gd35-integration/ui-evidence/credits-gd35-desktop.png" \
  "$ROOT/reports/gd35-integration/ui-evidence/credits-gd35-mobile.png"; do
  [[ -s "$evidence" ]] || { echo "Thiếu ảnh/quan sát UI QA: $evidence" >&2; exit 2; }
done

TMP="${OUT}.tmp"
rm -f "$TMP"
mkdir -p "$(dirname "$OUT")"
cd "$ROOT"
zip -q -X -r "$TMP" . \
  -x '.git/*' '.venv/*' '.local/*' '.video-hang-loat-data/*' \
     '.env' '.env.*' \
     '*/__pycache__/*' '*.pyc' '.pytest_cache/*' '.render-tmp/*' \
     'benchmarks/*' 'assets/demo/output/*' 'assets/demo/sample-verification.json' \
     'reports/stage2-batch20/media/*' 'reports/stage2-batch20/videos/*' \
     'reports/stage3-batch20/videos/*' 'reports/stage3-batch20/media/*' \
     'reports/gd35-integration/smoke-media' 'reports/gd35-integration/smoke-media/*' \
     'reports/vieneu-smoke.wav'
zip -q -X "$TMP" .env.example
zip -T "$TMP"
mv -f "$TMP" "$OUT"
printf 'ZIP Stage3: %s\n' "$OUT"
ls -lh "$OUT"
sha256sum "$OUT"
