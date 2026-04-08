# GEM Engine model importer by Thomas Laburthe
# Rebuilt on top of works from Björn Martin Paz

bl_info = {
	"name": "GEM Engine model importer",
	"description": "Import model files (.def, .mdl, .ply) from GEM Engine games such as Men of War or Call to Arms.",
	"author": "Thomas Laburthe, Björn Martins Paz",
	"version": (0, 0, 1),
	"blender": (4, 2, 0),
	"location": "Import",
	#"warning": "Unfinished",
	"wiki_url": "",
	"category": "Import-Export",
}

if ("bpy" in locals()):
	import imp

	if ("import_mdl" in locals()):
		imp.reload(import_mdl)

import bpy

from bpy.props import (
	BoolProperty,
	StringProperty
)

from bpy_extras.io_utils import (
	ImportHelper
)

class ImportDEF(bpy.types.Operator, ImportHelper):
	"""Load a GEM Engine game model"""
	bl_idname = "wm.gem_def_import"
	bl_label = "Import model"
	bl_options = {'UNDO', 'PRESET'}

	directory: StringProperty()

	filename_ext = ".def"

	filter_glob: StringProperty(
		default = "*.def",
		options = {'HIDDEN'}
	)

	import_animations: BoolProperty(
		name = "Import animations",
		description = "Import animations",
		default = False,
	)

	def execute(self, context):
		from . import import_mdl

		keywords = self.as_keywords()

		return import_mdl.load(self, context, **keywords)
	
	def draw(self, context):
		layout = self.layout

		header, body = layout.panel("GEM_DEF_import_settings", default_closed=False)
		header.label(text="Settings")
		body.prop(self, "import_animations")

def menu_func_import(self, context):
	self.layout.operator(ImportDEF.bl_idname, text="GEM Engine (.def)")

def register():
	bpy.utils.register_class(ImportDEF)
	bpy.types.TOPBAR_MT_file_import.append(menu_func_import)

def unregister():
	bpy.utils.unregister_class(ImportDEF)
	bpy.types.TOPBAR_MT_file_import.remove(menu_func_import)

if __name__ == "__main__":
	register()