extends SceneTree
## Rasterises the vector icon sources into the PNG sizes Android requires.
##
##   godot --headless --path . --script tools/make_icon_pngs.gd
##
## The SVGs are the source of truth; the PNGs are build artifacts that Godot and
## the Play Console need.

const JOBS := [
	{"src": "res://icon.svg", "out": "res://assets/sprites/icon_512.png", "target": 512.0, "base": 128.0},
	{"src": "res://icon.svg", "out": "res://assets/sprites/icon_192.png", "target": 192.0, "base": 128.0},
	{"src": "res://assets/sprites/adaptive_foreground.svg",
		"out": "res://assets/sprites/adaptive_foreground_432.png", "target": 432.0, "base": 432.0},
	{"src": "res://assets/sprites/adaptive_background.svg",
		"out": "res://assets/sprites/adaptive_background_432.png", "target": 432.0, "base": 432.0},
	{"src": "res://assets/sprites/adaptive_monochrome.svg",
		"out": "res://assets/sprites/adaptive_monochrome_432.png", "target": 432.0, "base": 432.0},
]


func _init() -> void:
	var failures := 0
	for job: Dictionary in JOBS:
		var source_path: String = job["src"]
		var output_path: String = job["out"]
		var text := FileAccess.get_file_as_string(source_path)
		if text.is_empty():
			push_error("Could not read %s" % source_path)
			failures += 1
			continue
		var image := Image.new()
		var scale: float = float(job["target"]) / float(job["base"])
		var error := image.load_svg_from_string(text, scale)
		if error != OK:
			push_error("SVG rasterise failed for %s (error %d)" % [source_path, error])
			failures += 1
			continue
		error = image.save_png(output_path)
		if error != OK:
			push_error("PNG save failed for %s (error %d)" % [output_path, error])
			failures += 1
			continue
		print("saved %-58s %dx%d" % [output_path, image.get_width(), image.get_height()])
	quit(1 if failures > 0 else 0)
