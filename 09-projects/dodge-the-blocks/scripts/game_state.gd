extends Node
## Autoload: GameState
##
## The only thing that survives a scene change: which mode the player picked and
## the result of the last run. Deliberately tiny - gameplay state belongs in the
## game scene, not in a global.

signal mode_changed(mode: int)

var mode: int = GameConfig.Mode.CLASSIC
var last_score := 0
var last_time := 0.0
var last_is_new_best := false
var last_objective_met := false


func set_mode(value: int) -> void:
	var clamped := clampi(value, 0, GameConfig.MODE_COUNT - 1)
	if clamped == mode:
		return
	mode = clamped
	mode_changed.emit(mode)


func mode_key() -> String:
	return GameConfig.mode_key(mode)


func mode_label() -> String:
	return GameConfig.mode_label(mode)


## Called by the game scene once a run finishes.
func record_result(score: int, run_time: float, is_new_best: bool, objective_met: bool) -> void:
	last_score = maxi(0, score)
	last_time = maxf(0.0, run_time)
	last_is_new_best = is_new_best
	last_objective_met = objective_met


func best_for_current_mode() -> int:
	return Save.get_best(mode_key())
