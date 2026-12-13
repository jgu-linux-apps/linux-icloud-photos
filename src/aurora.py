"""Motyw „Aurora”: pastelowe szkło (jasny) / zorza na granatowym tle (ciemny), gradient fiolet → cyjan,
poświata po najechaniu. Wariant jasny/ciemny wybiera się sam według systemu. „System” = zwykła Adwaita.

Kolory Adwaity nadpisywane są w osobnym dostawcy CSS (zmiana na żywo, bez restartu). libadwaita ≥ 1.6 czyta
zmienne CSS (--window-bg-color), starsze – @define-color, więc blok kolorów powstaje dla wersji, na której
aplikacja działa."""
import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gdk, Gtk  # noqa: E402

THEMES = ("system", "aurora", "glass")

COLORS = {
    False: dict(window_bg="#f4f1ff", window_fg="#1f1a3a", view_bg="rgba(255,255,255,0.70)", view_fg="#1f1a3a",
                headerbar_bg="rgba(255,255,255,0.58)", headerbar_fg="#1f1a3a", sidebar_bg="rgba(255,255,255,0.30)",
                sidebar_fg="#1f1a3a", card_bg="rgba(255,255,255,0.75)", card_fg="#1f1a3a",
                popover_bg="#fbfaff", popover_fg="#1f1a3a", dialog_bg="#fbfaff", dialog_fg="#1f1a3a",
                accent_bg="#7c5cff", accent_fg="#ffffff", accent="#6d4dff"),
    True: dict(window_bg="#0c0e1a", window_fg="#ecebff", view_bg="rgba(255,255,255,0.03)", view_fg="#ecebff",
               headerbar_bg="rgba(255,255,255,0.04)", headerbar_fg="#ecebff", sidebar_bg="rgba(255,255,255,0.012)",
               sidebar_fg="#ecebff", card_bg="rgba(255,255,255,0.05)", card_fg="#ecebff",
               popover_bg="#161a2e", popover_fg="#ecebff", dialog_bg="#161a2e", dialog_fg="#ecebff",
               accent_bg="#8b5cf6", accent_fg="#ffffff", accent="#22d3ee"),
}

EXTRA = {
    False: """
window.background:not(.aurora-off) {
  background-image: linear-gradient(135deg, #f6f2ff 0%, #eef8ff 55%, #fff4f8 100%);
}
headerbar { box-shadow: inset 0 -1px alpha(#7c5cff, 0.12); }
.navigation-sidebar > row:selected, listview > row:selected, list.content > row:selected {
  background-image: linear-gradient(90deg, #7c5cff, #22b8e6); color: #ffffff;
  box-shadow: 0 6px 18px alpha(#7c5cff, 0.30);
}
.navigation-sidebar > row:hover:not(:selected), listview > row:hover:not(:selected) {
  background-color: #ffffff;
  box-shadow: 0 0 0 1.5px alpha(#7c5cff, 0.55), 0 8px 22px alpha(#7c5cff, 0.25);
}
button.suggested-action {
  background-image: linear-gradient(90deg, #7c5cff, #22b8e6); color: #ffffff;
  box-shadow: 0 6px 18px alpha(#7c5cff, 0.40);
}
""",
    True: """
window.background:not(.aurora-off) {
  background-image: radial-gradient(ellipse at 12% -5%, alpha(#22d3ee, 0.20), transparent 55%),
                    radial-gradient(ellipse at 100% 105%, alpha(#a855f7, 0.24), transparent 55%);
}
headerbar { box-shadow: inset 0 -1px alpha(#ffffff, 0.07); }
.navigation-sidebar > row:selected, listview > row:selected, list.content > row:selected {
  background-image: linear-gradient(90deg, alpha(#a855f7, 0.60), alpha(#22d3ee, 0.48)); color: #ffffff;
  box-shadow: 0 6px 18px alpha(#a855f7, 0.30);
}
.navigation-sidebar > row:hover:not(:selected), listview > row:hover:not(:selected) {
  background-color: alpha(#ffffff, 0.05);
  box-shadow: 0 0 0 1px alpha(#22d3ee, 0.55), 0 0 20px alpha(#22d3ee, 0.28);
}
button.suggested-action {
  background-image: linear-gradient(90deg, #a855f7, #22d3ee); color: #ffffff;
  box-shadow: 0 0 18px alpha(#a855f7, 0.45);
}
""",
}

COMMON = """
.navigation-sidebar > row, listview > row { border-radius: 11px; transition: box-shadow 150ms, background 150ms; }
.navigation-sidebar > row { margin: 1px 6px; }
"""

# Motyw „Szklany": neutralne, mocno przezroczyste panele (jak macOS/iOS „vibrancy”) zamiast
# fioletowo-cyjanowego gradientu Aurory. Prawdziwe rozmycie tła za oknem daje suwak
# „Rozmyte tło ze zdjęć” (SettingsDialog.glass_scale) - ten motyw dba o to, żeby panele nad nim
# (pasek przełącznika Lata/Miesiące, paski boczne, karty) wyglądały jak matowe szkło, a nie
# zwykłe, nieprzezroczyste tło systemowe.
GLASS_COLORS = {
    False: dict(window_bg="#eef0f5", window_fg="#1b1d22", view_bg="rgba(255,255,255,0.46)", view_fg="#1b1d22",
                headerbar_bg="rgba(255,255,255,0.40)", headerbar_fg="#1b1d22", sidebar_bg="rgba(255,255,255,0.22)",
                sidebar_fg="#1b1d22", card_bg="rgba(255,255,255,0.55)", card_fg="#1b1d22",
                popover_bg="rgba(250,250,252,0.92)", popover_fg="#1b1d22", dialog_bg="rgba(250,250,252,0.92)",
                dialog_fg="#1b1d22", accent_bg="#3b82f6", accent_fg="#ffffff", accent="#2563eb"),
    True: dict(window_bg="#0e0f14", window_fg="#eef0f5", view_bg="rgba(255,255,255,0.045)", view_fg="#eef0f5",
               headerbar_bg="rgba(255,255,255,0.045)", headerbar_fg="#eef0f5", sidebar_bg="rgba(255,255,255,0.02)",
               sidebar_fg="#eef0f5", card_bg="rgba(255,255,255,0.065)", card_fg="#eef0f5",
               popover_bg="rgba(26,27,34,0.92)", popover_fg="#eef0f5", dialog_bg="rgba(26,27,34,0.92)",
               dialog_fg="#eef0f5", accent_bg="#60a5fa", accent_fg="#0e0f14", accent="#60a5fa"),
}

GLASS_EXTRA = {
    False: """
/* tło jak rozmyta tapeta macOS: miękkie, zachodzące na siebie plamy koloru zamiast twardych pasów -
   GTK4 CSS nie ma prawdziwego rozmycia, więc złudzenie blur dajemy wieloma miękkimi gradientami */
window.background {
  /* Podkład pod prawdziwym blurem zdjęcia (Backdrop/set_glass): zanim rozmyta tekstura się pojawi
     (albo gdy bieżący album jest pusty), zwykły neutralny szary - żaden sztuczny gradient tutaj,
     bo nakładałby się kolorem na prawdziwe rozmyte zdjęcie i brudził je (stąd dawna różowa mgła). */
  background-color: #cfd3da;
}
headerbar {
  background-color: rgba(255,255,255,0.46);
  box-shadow: inset 0 1px 0 alpha(#ffffff, 0.8), inset 0 -1px 0 alpha(#000000, 0.05), 0 1px 20px alpha(#000000, 0.07);
}
.section-title { color: #14151a; text-shadow: 0 1px 3px alpha(#ffffff, 0.7), 0 1px 6px alpha(#ffffff, 0.5); }
.section-sub { color: alpha(#14151a, 0.75); text-shadow: 0 1px 3px alpha(#ffffff, 0.7), 0 1px 6px alpha(#ffffff, 0.5); }
.navigation-sidebar {
  background-color: rgba(255,255,255,0.28);
  /* miękkie przejście do prawej strony zamiast twardej linii - szeroki, rozmyty cień zamiast 1px krawędzi */
  box-shadow: inset -28px 0 24px -24px alpha(#000000, 0.12), inset -1px 0 0 alpha(#ffffff, 0.4);
}
.navigation-sidebar > row:selected, listview > row:selected, list.content > row:selected {
  background-color: rgba(255,255,255,0.80); color: #15161b;
  box-shadow: 0 1px 1px alpha(#000000, 0.06), 0 6px 16px alpha(#000000, 0.10), inset 0 1px 0 alpha(#ffffff, 0.9);
}
.navigation-sidebar > row:hover:not(:selected), listview > row:hover:not(:selected) {
  background-color: rgba(255,255,255,0.45);
}
.browse-seg {
  background-color: rgba(230,230,236,0.62);
  border-radius: 9px;
  box-shadow: inset 0 1px 1px alpha(#000000, 0.08), inset 0 0 0 1px alpha(#ffffff, 0.55), 0 2px 8px alpha(#000000, 0.12);
}
.browse-seg button.active-seg {
  background-color: rgba(255,255,255,0.97);
  box-shadow: 0 1px 1px alpha(#000000, 0.10), 0 2px 8px alpha(#000000, 0.22);
}
.browse-card {
  background-color: rgba(255,255,255,0.55);
  box-shadow: inset 0 1px 0 alpha(#ffffff, 0.8), inset 0 0 0 1px alpha(#ffffff, 0.35), 0 8px 20px alpha(#000000, 0.14);
}
.browse-crumb { background-color: rgba(255,255,255,0.32); border-radius: 10px; }
popover > contents, .background.popover { background-color: rgba(250,250,253,0.86); }
button.suggested-action { background-color: #3b82f6; color: #ffffff; box-shadow: 0 2px 10px alpha(#3b82f6, 0.45); }
""",
    True: """
window.background {
  /* jak w jasnym wariancie: żaden sztuczny gradient - prawdziwy blur zdjęcia (Backdrop) robi tu robotę */
  background-color: #17181e;
}
headerbar {
  background-color: rgba(255,255,255,0.055);
  box-shadow: inset 0 1px 0 alpha(#ffffff, 0.08), 0 1px 20px alpha(#000000, 0.4);
}
.section-title { color: #f2f3f7; text-shadow: 0 1px 4px alpha(#000000, 0.7), 0 1px 8px alpha(#000000, 0.5); }
.section-sub { color: alpha(#f2f3f7, 0.75); text-shadow: 0 1px 4px alpha(#000000, 0.7), 0 1px 8px alpha(#000000, 0.5); }
.navigation-sidebar {
  background-color: rgba(255,255,255,0.03);
  box-shadow: inset -28px 0 24px -24px alpha(#000000, 0.25), inset -1px 0 0 alpha(#ffffff, 0.05);
}
.navigation-sidebar > row:selected, listview > row:selected, list.content > row:selected {
  background-color: rgba(255,255,255,0.13); color: #f2f3f7;
  box-shadow: 0 6px 16px alpha(#000000, 0.35), inset 0 1px 0 alpha(#ffffff, 0.14);
}
.navigation-sidebar > row:hover:not(:selected), listview > row:hover:not(:selected) {
  background-color: rgba(255,255,255,0.065);
}
.browse-seg {
  background-color: rgba(10,10,16,0.55);
  border-radius: 9px;
  box-shadow: inset 0 1px 1px alpha(#000000, 0.3), inset 0 0 0 1px alpha(#ffffff, 0.08), 0 2px 8px alpha(#000000, 0.3);
}
.browse-seg button.active-seg {
  background-color: rgba(255,255,255,0.30);
  box-shadow: 0 1px 1px alpha(#000000, 0.3), 0 2px 8px alpha(#000000, 0.4);
}
.browse-card {
  background-color: rgba(255,255,255,0.14);
  box-shadow: inset 0 1px 0 alpha(#ffffff, 0.12), inset 0 0 0 1px alpha(#ffffff, 0.10), 0 8px 20px alpha(#000000, 0.4);
}
.browse-crumb { background-color: rgba(255,255,255,0.05); border-radius: 10px; }
popover > contents, .background.popover { background-color: rgba(22,23,32,0.88); }
button.suggested-action { background-color: #60a5fa; color: #0e0f14; box-shadow: 0 2px 12px alpha(#60a5fa, 0.5); }
""",
}


def _color_block(c):
    if (Adw.get_major_version(), Adw.get_minor_version()) >= (1, 6):
        return ":root {\n" + "".join(f"  --{k.replace('_', '-')}-color: {v};\n" for k, v in c.items()) + "}\n"
    return "".join(f"@define-color {k}_color {v};\n" for k, v in c.items())


def css_for(dark, extra="", theme="aurora"):
    if theme == "glass":
        return _color_block(GLASS_COLORS[dark]) + GLASS_EXTRA[dark] + COMMON + extra
    return _color_block(COLORS[dark]) + EXTRA[dark] + COMMON + extra


class AuroraTheme:
    """apply('aurora' | 'glass' | 'system'); po zmianie jasny/ciemny w systemie przelicza się sam.
    extra: dodatkowe reguły konkretnej aplikacji (np. bardziej przezroczysty pasek boczny)."""

    def __init__(self, extra=None):
        self.name = "system"
        self.extra = extra or {False: "", True: ""}
        self.provider = None
        Adw.StyleManager.get_default().connect("notify::dark", lambda *_: self._reload())

    def apply(self, name):
        self.name = name if name in THEMES else "system"
        self._reload()

    def _reload(self):
        display = Gdk.Display.get_default()
        if self.provider is not None:
            Gtk.StyleContext.remove_provider_for_display(display, self.provider)
            self.provider = None
        if self.name not in ("aurora", "glass"):
            return
        dark = Adw.StyleManager.get_default().get_dark()
        css = css_for(dark, self.extra.get(dark, ""), theme=self.name)
        self.provider = Gtk.CssProvider()
        if hasattr(self.provider, "load_from_string"):
            self.provider.load_from_string(css)
        else:
            self.provider.load_from_data(css, -1)
        Gtk.StyleContext.add_provider_for_display(display, self.provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION + 1)
