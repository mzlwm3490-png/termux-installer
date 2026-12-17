# Generated startup hook: run after the Kivy App.on_start event.
try:
    import abomzlom_runtime_bootstrap
except Exception as _bootstrap_error:
    print('[APKBuilder] startup hook import failed:', _bootstrap_error)
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.lang.builder import Builder
from code import Dd
#Builder.load_file('myapp.kv')

class Myapp(App):
	def build(self):
		return Dd()
	pass

if __name__=='__main__':
	
	Myapp().run()
