# -*- coding: utf-8 -*-
# Kivy hooks run after on_start; non-Kivy p4a apps use Android main looper.
try:
    from kivy.app import App
    from kivy.clock import Clock
    _original_app_run = App.run
    _installed = False
    _HAS_KIVY = True
except Exception:
    App = None
    Clock = None
    _original_app_run = None
    _installed = False
    _HAS_KIVY = False

def _request_selected_permissions(_dt=None):
    try:
        from android_runtime import initialize_android_permissions
        initialize_android_permissions()
    except Exception as exc:
        print('[APKBuilder] runtime permission request failed:', exc)

def _attach_selected_watermark(_dt=None):
    try:
        from watermark_overlay import attach_watermark
        attach_watermark()
    except Exception as exc:
        print('[APKBuilder] watermark attach failed:', exc)

def _after_app_start(_app=None):
    def _dismiss_loading(_dt=None):
        try:
            from android import loadingscreen
            loadingscreen.hide_loading_screen()
        except Exception as exc:
            print('[APKBuilder] loading screen hide skipped:', exc)
    if Clock is not None:
        Clock.schedule_once(_dismiss_loading, 0.05)
        Clock.schedule_once(_request_selected_permissions, 0.25)
        Clock.schedule_once(_attach_selected_watermark, 0.45)
    else:
        _dismiss_loading()
        _request_selected_permissions(None)
        _attach_selected_watermark(None)

def _run_with_startup_hooks(self, *args, **kwargs):
    self.bind(on_start=lambda *_: _after_app_start(self))
    return _original_app_run(self, *args, **kwargs)

if _HAS_KIVY and not _installed:
    App.run = _run_with_startup_hooks
    _installed = True
elif not _HAS_KIVY:
    try:
        from jnius import autoclass, PythonJavaClass, java_method
        class _StartupRunnable(PythonJavaClass):
            __javainterfaces__ = ['java/lang/Runnable']
            __javacontext__ = 'app'
            def __init__(self):
                super().__init__()
            @java_method('()V')
            def run(self):
                _after_app_start()
        Handler = autoclass('android.os.Handler')
        Looper = autoclass('android.os.Looper')
        handler = Handler(Looper.getMainLooper())
        handler.postDelayed(_StartupRunnable(), 1200)
    except Exception as exc:
        print('[APKBuilder] non-Kivy startup scheduling failed:', exc)
