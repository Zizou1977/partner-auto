from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.utils import platform

Window.clearcolor = (0.08, 0.08, 0.1, 1)

class CarDashboard(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cols = 3
        self.padding = 20
        self.spacing = 20

        boutons = [
            ("Google Maps", "com.google.android.apps.maps"),
            ("Waze", "com.waze"),
            ("YouTube", "com.google.android.youtube"),
            ("Telephone", "com.samsung.android.dialer"),
            ("Spotify", "com.spotify.music"),
            ("Parametres", "com.android.settings")
        ]

        for texte, pkg in boutons:
            btn = Button(
                text=texte,
                font_size='24sp',
                bold=True,
                background_color=(0.15, 0.45, 0.85, 1)
            )
            btn.bind(on_press=lambda instance, p=pkg: self.ouvrir_app_android(p))
            self.add_widget(btn)

    def ouvrir_app_android(self, package_name):
        if platform == 'android':
            from jnius import autoclass
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            activity = PythonActivity.mActivity
            pm = activity.getPackageManager()
            intent = pm.getLaunchIntentForPackage(package_name)
            if intent:
                activity.startActivity(intent)

class PartnerAutoApp(App):
    def build(self):
        return CarDashboard()

if __name__ == '__main__':
    PartnerAutoApp().run()
