extends Node
## Development helper: launches the real screens in a rendering window and saves
## PNG captures to build/screenshots/. Not part of the exported game.
##
##   godot --path . res://tests/visual_capture.tscn
##
## It exists so layout can be checked at more than one aspect ratio without
## clicking through the game by hand after every tweak.

const OUT_DIR := "res://build/screenshots"


func _ready() -> void:
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(OUT_DIR))
	await get_tree().process_frame

	print("Capturing at 720x1280 (9:16)")
	await _capture_set(Vector2i(720, 1280), "9x16")

	print("Capturing at 450x1000 (9:20)")
	await _capture_set(Vector2i(450, 1000), "9x20")

	print("Capturing at 720x960 (3:4)")
	await _capture_set(Vector2i(720, 960), "3x4")

	await _capture_extras()

	GameState.set_mode(GameConfig.Mode.CLASSIC)
	get_tree().quit(0)


func _capture_extras() -> void:
	print("Capturing secondary screens at 720x1280")
	get_window().size = Vector2i(720, 1280)
	await get_tree().create_timer(0.5).timeout

	var menu := (load("res://scenes/main_menu.tscn") as PackedScene).instantiate()
	add_child(menu)
	await get_tree().create_timer(0.9).timeout
	menu._on_how_to_pressed()
	await get_tree().create_timer(0.25).timeout
	await _save("menu_howto_9x16.png")
	menu.queue_free()
	await get_tree().process_frame

	var settings := (load("res://scenes/settings.tscn") as PackedScene).instantiate()
	add_child(settings)
	await get_tree().create_timer(0.9).timeout
	await _save("settings_9x16.png")
	settings.queue_free()
	await get_tree().process_frame

	GameState.set_mode(GameConfig.Mode.CHALLENGE)
	var challenge := (load("res://scenes/game.tscn") as PackedScene).instantiate()
	add_child(challenge)
	await get_tree().create_timer(1.7).timeout
	await _save("game_challenge_9x16.png")
	challenge.queue_free()
	await get_tree().process_frame
	GameState.set_mode(GameConfig.Mode.CLASSIC)


func _capture_set(window_size: Vector2i, suffix: String) -> void:
	get_window().size = window_size
	await get_tree().create_timer(0.5).timeout

	var menu := (load("res://scenes/main_menu.tscn") as PackedScene).instantiate()
	add_child(menu)
	await get_tree().create_timer(0.9).timeout
	await _save("menu_%s.png" % suffix)
	menu.queue_free()
	await get_tree().process_frame

	GameState.set_mode(GameConfig.Mode.CLASSIC)
	var game := (load("res://scenes/game.tscn") as PackedScene).instantiate()
	add_child(game)
	await get_tree().create_timer(1.7).timeout
	await _save("game_%s.png" % suffix)

	game._pause()
	await get_tree().create_timer(0.4).timeout
	await _save("pause_%s.png" % suffix)
	game._resume()
	await get_tree().create_timer(0.3).timeout

	game._end_run(false)
	await get_tree().create_timer(1.4).timeout
	await _save("game_over_%s.png" % suffix)

	game.queue_free()
	await get_tree().process_frame
	await get_tree().process_frame


func _save(file_name: String) -> void:
	await RenderingServer.frame_post_draw
	var image := get_viewport().get_texture().get_image()
	var path := "%s/%s" % [OUT_DIR, file_name]
	var error := image.save_png(path)
	if error == OK:
		print("  saved %s (%dx%d)" % [file_name, image.get_width(), image.get_height()])
	else:
		push_error("Could not save %s (error %d)" % [file_name, error])
