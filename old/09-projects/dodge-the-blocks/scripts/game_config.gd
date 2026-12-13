class_name GameConfig
extends RefCounted
## Single source of truth for tuning values.
##
## Nothing here touches the scene tree, so every number can be unit tested.
## Change a difficulty curve here and all three modes follow.

enum Mode { CLASSIC = 0, CHALLENGE = 1, PRACTICE = 2 }

const MODE_COUNT := 3
const MODE_KEYS: Array[String] = ["classic", "challenge", "practice"]
const MODE_LABELS: Array[String] = ["Classic", "Challenge", "Practice"]

## Survival time that earns one point.
const POINTS_PER_SECOND := 10.0
## Awarded when an obstacle passes within this many pixels without hitting.
const NEAR_MISS_BONUS := 15
const NEAR_MISS_WINDOW := 34.0
## Score interval that triggers the milestone flash.
const MILESTONE_STEP := 250

const MODES := {
	Mode.CLASSIC: {
		"key": "classic",
		"label": "Classic",
		"blurb": "Survive as long as you can",
		"start_speed": 300.0,
		"max_speed": 760.0,
		"acceleration": 8.5,
		"start_interval": 1.05,
		"min_interval": 0.40,
		"interval_decay": 0.010,
		"goal_time": 0.0,
		"shield_cooldown": 11.0,
	},
	Mode.CHALLENGE: {
		"key": "challenge",
		"label": "Challenge",
		"blurb": "Hold out for 60 seconds",
		"start_speed": 340.0,
		"max_speed": 900.0,
		"acceleration": 13.0,
		"start_interval": 0.95,
		"min_interval": 0.34,
		"interval_decay": 0.011,
		"goal_time": 60.0,
		"shield_cooldown": 11.0,
	},
	Mode.PRACTICE: {
		"key": "practice",
		"label": "Practice",
		"blurb": "Slower blocks, wider gaps",
		"start_speed": 190.0,
		"max_speed": 420.0,
		"acceleration": 3.2,
		"start_interval": 1.35,
		"min_interval": 0.75,
		"interval_decay": 0.004,
		"goal_time": 0.0,
		"shield_cooldown": 6.0,
	},
}


static func preset(mode: int) -> Dictionary:
	return MODES.get(mode, MODES[Mode.CLASSIC]) as Dictionary


static func mode_key(mode: int) -> String:
	return str(preset(mode)["key"])


static func mode_label(mode: int) -> String:
	return str(preset(mode)["label"])


static func mode_blurb(mode: int) -> String:
	return str(preset(mode)["blurb"])


## Fall speed in pixels per second after `elapsed` seconds of play.
static func speed_at(mode: int, elapsed: float) -> float:
	var p := preset(mode)
	var v := float(p["start_speed"]) + float(p["acceleration"]) * maxf(0.0, elapsed)
	return minf(float(p["max_speed"]), v)


## Seconds between spawns after `elapsed` seconds of play.
static func spawn_interval_at(mode: int, elapsed: float) -> float:
	var p := preset(mode)
	var v := float(p["start_interval"]) - float(p["interval_decay"]) * maxf(0.0, elapsed)
	return maxf(float(p["min_interval"]), v)


static func score_for_time(elapsed: float) -> int:
	return int(floor(maxf(0.0, elapsed) * POINTS_PER_SECOND))


static func goal_time(mode: int) -> float:
	return float(preset(mode)["goal_time"])


static func shield_cooldown(mode: int) -> float:
	return float(preset(mode)["shield_cooldown"])
