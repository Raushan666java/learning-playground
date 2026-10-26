extends Node
## Autoload: Save
##
## Owns the single JSON file in user:// that holds best scores, settings and a
## little play statistics. Every value read from disk passes through
## `sanitize()`, so a deleted, truncated or hand-edited file cannot crash the
## game or produce nonsense scores.

const DEFAULT_SAVE_PATH := "user://dodge_save.json"
const SAVE_VERSION := 1

signal saved()

## Raw dictionary as last loaded or written.
var data: Dictionary = {}
## Overridable so the test suite can use its own file instead of the player's.
var save_path := DEFAULT_SAVE_PATH
## Human readable note about how the last load went. Used by tests and the
## settings screen, never by gameplay.
var last_load_note := "not loaded"


func _ready() -> void:
	reload()


# ---------------------------------------------------------------- defaults

static func default_data() -> Dictionary:
	return {
		"version": SAVE_VERSION,
		"best": {"classic": 0, "challenge": 0, "practice": 0},
		"settings": {"music": 0.7, "sfx": 0.8, "vibrate": true, "touch_controls": true},
		"stats": {"runs": 0, "total_time": 0.0},
	}


# ---------------------------------------------------------------- loading

func reload() -> void:
	data = default_data()
	last_load_note = "defaults"

	if not FileAccess.file_exists(save_path):
		return

	var file := FileAccess.open(save_path, FileAccess.READ)
	if file == null:
		last_load_note = "unreadable (error %d)" % FileAccess.get_open_error()
		return

	var text := file.get_as_text()
	file.close()

	var parsed: Variant = JSON.parse_string(text)
	if typeof(parsed) != TYPE_DICTIONARY:
		_quarantine(text, "not a JSON object")
		return

	data = sanitize(parsed as Dictionary)
	last_load_note = "loaded"


## Keeps a copy of a broken save so the player can be debugged, then falls back
## to defaults. Never throws.
func _quarantine(text: String, reason: String) -> void:
	last_load_note = "corrupt: " + reason
	push_warning("Save file rejected (%s); using defaults." % reason)
	var file := FileAccess.open(save_path + ".corrupt", FileAccess.WRITE)
	if file != null:
		file.store_string(text)
		file.close()


## Returns a valid dictionary no matter what `raw` contains.
static func sanitize(raw: Dictionary) -> Dictionary:
	var clean := default_data()

	var raw_best: Variant = raw.get("best", null)
	if typeof(raw_best) == TYPE_DICTIONARY:
		var best: Dictionary = clean["best"]
		for key: String in best.keys():
			best[key] = maxi(0, int(_number((raw_best as Dictionary).get(key, 0), 0.0)))

	var raw_settings: Variant = raw.get("settings", null)
	if typeof(raw_settings) == TYPE_DICTIONARY:
		var s: Dictionary = clean["settings"]
		var incoming := raw_settings as Dictionary
		s["music"] = clampf(_number(incoming.get("music", 0.7), 0.7), 0.0, 1.0)
		s["sfx"] = clampf(_number(incoming.get("sfx", 0.8), 0.8), 0.0, 1.0)
		s["vibrate"] = _boolean(incoming.get("vibrate", true), true)
		s["touch_controls"] = _boolean(incoming.get("touch_controls", true), true)

	var raw_stats: Variant = raw.get("stats", null)
	if typeof(raw_stats) == TYPE_DICTIONARY:
		var st: Dictionary = clean["stats"]
		var incoming_stats := raw_stats as Dictionary
		st["runs"] = maxi(0, int(_number(incoming_stats.get("runs", 0), 0.0)))
		st["total_time"] = maxf(0.0, _number(incoming_stats.get("total_time", 0.0), 0.0))

	return clean


static func _number(value: Variant, fallback: float) -> float:
	var out := fallback
	match typeof(value):
		TYPE_INT, TYPE_FLOAT:
			out = float(value)
		TYPE_BOOL:
			out = 1.0 if value else 0.0
		TYPE_STRING, TYPE_STRING_NAME:
			var text := str(value).strip_edges()
			if text.is_valid_float():
				out = text.to_float()
	if is_nan(out) or is_inf(out):
		return fallback
	return out


static func _boolean(value: Variant, fallback: bool) -> bool:
	match typeof(value):
		TYPE_BOOL:
			return value
		TYPE_INT, TYPE_FLOAT:
			return float(value) != 0.0
		TYPE_STRING, TYPE_STRING_NAME:
			return str(value).to_lower() in ["true", "1", "yes", "on"]
	return fallback


# ---------------------------------------------------------------- scores

func get_best(mode_key: String) -> int:
	var best: Dictionary = data.get("best", {})
	return maxi(0, int(best.get(mode_key, 0)))


## Records a finished run. Returns true when it beat the stored best.
func submit_run(mode_key: String, score: int, run_time: float) -> bool:
	var safe_score := maxi(0, score)
	var is_best := safe_score > get_best(mode_key)
	if is_best:
		(data["best"] as Dictionary)[mode_key] = safe_score

	var stats: Dictionary = data["stats"]
	stats["runs"] = int(stats.get("runs", 0)) + 1
	stats["total_time"] = float(stats.get("total_time", 0.0)) + maxf(0.0, run_time)

	persist()
	return is_best


# ---------------------------------------------------------------- settings

func get_setting(key: String, fallback: Variant) -> Variant:
	var settings: Dictionary = data.get("settings", {})
	return settings.get(key, fallback)


func set_setting(key: String, value: Variant) -> void:
	(data["settings"] as Dictionary)[key] = value
	persist()


# ---------------------------------------------------------------- writing

func persist() -> bool:
	var file := FileAccess.open(save_path, FileAccess.WRITE)
	if file == null:
		push_warning("Could not write save file (error %d)." % FileAccess.get_open_error())
		return false
	file.store_string(JSON.stringify(data, "\t"))
	file.close()
	saved.emit()
	return true


## Test helper: wipes the in-memory copy without touching disk.
func reset_in_memory() -> void:
	data = default_data()
	last_load_note = "reset"
