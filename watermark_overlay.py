# -*- coding: utf-8 -*-
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.label import Label

_watermark_attached = False
_watermark_layer = None

def attach_watermark(*args):
    global _watermark_attached, _watermark_layer
    if _watermark_attached:
        return
    try:
        layer = FloatLayout(size=Window.size, size_hint=(None, None), pos=(0, 0))
        Window.bind(size=lambda _window, value: setattr(layer, "size", value))
        btn = Button(
            text="أبو مظلوم",
            size_hint=(None, None),
            size=(dp(104), dp(25)),
            pos_hint={"x": 0.012, "y": 0.012},
            font_size="8sp",
            background_normal="",
            background_color=(0.06, 0.09, 0.16, 0.72),
            color=(1, 1, 1, 1),
            padding=(dp(5), dp(2)),
        )
        def _show_ad(_instance):
            content = Label(text="تم بناء هذا التطبيق عبر منصة مدير البناء - تطوير محمد جميل سالم علي مجمل اللقب أبو مظلوم.", halign="center", valign="middle")
            content.bind(size=lambda inst, val: setattr(inst, "text_size", (val[0] - dp(24), None)))
            Popup(title="إعلان المطور", content=content, size_hint=(0.82, 0.42)).open()
        btn.bind(on_release=_show_ad)
        layer.add_widget(btn)
        Window.add_widget(layer)
        _watermark_layer = layer
        _watermark_attached = True
    except Exception as exc:
        print("[WatermarkOverlay] attach failed:", exc)
        _watermark_attached = False
