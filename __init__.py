# GEM Engine model importer by Gordon Beeman
# Thanks to Björn Martin Paz

bl_info = {
	"name": "GEM Engine model importer",
	"description": "Import model files (.def, .mdl, .ply) from GEM Engine games such as Men of War or Call to Arms.",
	"author": "Gordon Beeman, Björn Martins Paz",
	"version": (0, 0, 1),
	"blender": (4, 2, 0),
	"location": "Import",
	"warning": "Unfinished",
	"wiki_url": "",
	"category": "Import/Export",
}

def register():
	print("reg")

def unregister():
	print("unreg")

if __name__ == "__main__":
	register()