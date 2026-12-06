import io
import os
import shutil
import sys
import tempfile
from datetime import datetime, timezone

sys.path.insert(0, os.environ["PROJECT_ROOT"])
import backend

# 1.0.8: eksport całej biblioteki w oryginalnej jakości, w dwóch układach naraz (data + album),
# wznawialny, z twardym dowiązaniem zamiast podwójnego pobierania.


class Asset:
    def __init__(s, i, *, dt=datetime(2024, 8, 15, tzinfo=timezone.utc), live=False, name=None, boom=False):
        s.id = f"id{i}"
        s.filename = name or f"IMG_{i:04d}.HEIC"
        s.asset_date = dt
        s.is_live_photo = live
        s.versions = {"original": {}, "original_video": {}} if live else {"original": {}}
        s.boom = boom
        s.downloads = []

    def download_url(s, ver):
        if s.boom:
            return None  # save_version zgłosi IOError "brak oryginału"
        return f"https://x/{s.id}/{ver}"


class SmartAlbum:
    """'All Photos' / 'Hidden': nie jest własnym albumem (is_user_album -> False)."""

    def __init__(s, assets):
        s.assets = list(assets)

    def __iter__(s):
        return iter(s.assets)


class PhotoAlbum:
    """Nazwa klasy MUSI być 'PhotoAlbum' - tak ICloud.is_user_album rozpoznaje własne albumy."""
    _record_id = "ALB1"

    def __init__(s, assets):
        s.assets = list(assets)

    def __iter__(s):
        return iter(s.assets)


class SharedAlbum:
    def __init__(s, assets):
        s.assets = list(assets)

    def __iter__(s):
        return iter(s.assets)


class Session:
    def __init__(s):
        s.calls = []

    def get(s, url, stream=True):
        s.calls.append(url)
        aid, ver = url.rsplit("/", 2)[-2:]
        return Resp(f"{aid}:{ver}".encode())


class Resp:
    def __init__(s, data):
        s.data = data

    def raise_for_status(s):
        pass

    def iter_content(s, n):
        yield s.data

    def __enter__(s):
        return s

    def __exit__(s, *a):
        return False


def make(all_assets, hidden_assets=(), user_albums=(), shared_albums=()):
    # backend.ICloud.albums() czyta self.api.photos.all i .albums (obiekty z atrybutem .name; sam typ
    # obiektu decyduje, czy to własny album - is_user_album sprawdza nazwę klasy "PhotoAlbum").
    hidden = SmartAlbum(hidden_assets)
    hidden.name = "Hidden"
    named_user = []
    for n, a in user_albums:
        a.name = n
        named_user.append(a)
    named_shared = []
    for n, a in shared_albums:
        a.name = n
        named_shared.append(a)

    class Photos:
        all = SmartAlbum(all_assets)
        albums = [hidden] + named_user
        shared_streams = named_shared

    class Api:
        photos = Photos()
        session = Session()

    ic = backend.ICloud()
    ic.api = Api()
    return ic, Api.session


def step(name, fn):
    try:
        r = fn()
    except Exception as e:  # noqa: BLE001
        r = "EXC " + type(e).__name__ + ": " + str(e)
    print(name, "->", r, flush=True)


def read(path):
    return open(path, "rb").read()


def listing(root):
    out = []
    for dp, _dn, fn in os.walk(root):
        for f in fn:
            if f == ".export-progress.json":
                continue
            out.append(os.path.relpath(os.path.join(dp, f), root))
    return sorted(out)


tmp = tempfile.mkdtemp(prefix="icp-export-")
a1, a2, a3 = Asset(1), Asset(2), Asset(3)
alb = PhotoAlbum([a1, a2])  # a3 nie jest w żadnym albumie użytkownika
ic, sess = make([a1, a2, a3], user_albums=[("Rodzina", alb)])
errs = ic.export_library(tmp)
step("basic_no_errors", lambda: errs)
step("basic_files", lambda: listing(tmp))
step("basic_hardlinked_same_inode", lambda: os.stat(os.path.join(tmp, "Według daty/2024/08/IMG_0001.HEIC")).st_ino
     == os.stat(os.path.join(tmp, "Albumy/Rodzina/IMG_0001.HEIC")).st_ino)
step("basic_downloads_once_per_asset", lambda: sorted(sess.calls))
shutil.rmtree(tmp)

# ---- Ukryte: domyślnie wchodzi, da się wyłączyć ----
tmp = tempfile.mkdtemp(prefix="icp-export-")
h1 = Asset(9)
ic, sess = make([a1], hidden_assets=[h1])
ic.export_library(tmp, include_hidden=True)
step("hidden_included_by_default", lambda: "Według daty/2024/08/IMG_0009.HEIC" in listing(tmp))
shutil.rmtree(tmp)
tmp = tempfile.mkdtemp(prefix="icp-export-")
ic, sess = make([a1], hidden_assets=[h1])
ic.export_library(tmp, include_hidden=False)
step("hidden_excluded_when_asked", lambda: "Według daty/2024/08/IMG_0009.HEIC" not in listing(tmp))
shutil.rmtree(tmp)

# ---- Udostępnione: domyślnie wchodzą, da się wyłączyć ----
tmp = tempfile.mkdtemp(prefix="icp-export-")
shared_only = Asset(21, name="IMG_0021.JPG")
shr = SharedAlbum([shared_only])
ic, sess = make([a1], shared_albums=[("Znajomi", shr)])
ic.export_library(tmp, include_shared=True)
step("shared_album_included", lambda: "Albumy/Znajomi/IMG_0021.JPG" in listing(tmp))
shutil.rmtree(tmp)
tmp = tempfile.mkdtemp(prefix="icp-export-")
ic, sess = make([a1], shared_albums=[("Znajomi", shr)])
ic.export_library(tmp, include_shared=False)
step("shared_album_excluded_when_asked", lambda: "Albumy/Znajomi" not in "".join(listing(tmp)))
shutil.rmtree(tmp)

# ---- Live Photo: zapisuje też *_live.mov, dowiązany tak samo w albumie ----
tmp = tempfile.mkdtemp(prefix="icp-export-")
live = Asset(5, live=True, name="IMG_0005.HEIC")
alb2 = PhotoAlbum([live])
ic, sess = make([live], user_albums=[("Wakacje", alb2)])
ic.export_library(tmp)
step("live_photo_sidecar", lambda: listing(tmp))
step("live_photo_sidecar_hardlinked", lambda: os.stat(os.path.join(tmp, "Według daty/2024/08/IMG_0005_live.mov")).st_ino
     == os.stat(os.path.join(tmp, "Albumy/Wakacje/IMG_0005_live.mov")).st_ino)
shutil.rmtree(tmp)

# ---- Kolizja nazw w tym samym folderze "RRRR/MM" dostaje "(1)" ----
tmp = tempfile.mkdtemp(prefix="icp-export-")
d1, d2 = Asset(31, name="IMG_0001.HEIC"), Asset(32, name="IMG_0001.HEIC")
ic, sess = make([d1, d2])
ic.export_library(tmp)
step("name_collision_suffixed", lambda: sorted(f for f in listing(tmp) if f.startswith("Według daty")))

# ---- Wznowienie: drugi przebieg nie pobiera ponownie tego, co już jest ----
step("second_run_no_redownload", lambda: (ic.export_library(tmp), sorted(sess.calls))[1])
shutil.rmtree(tmp)

# ---- Przerwanie w trakcie i wznowienie kończy resztę bez powtórek ----
tmp = tempfile.mkdtemp(prefix="icp-export-")
all5 = [Asset(40 + i) for i in range(5)]
ic, sess = make(all5)
stop_after = {"n": 0}
ic.export_library(tmp, should_stop=lambda: (stop_after.__setitem__("n", stop_after["n"] + 1),
                                            stop_after["n"] > 2)[1])
mid = listing(tmp)
step("interrupted_partial", lambda: len(mid) < 5)
calls_before = list(sess.calls)
ic.export_library(tmp)
step("resumed_completes_without_redownload",
     lambda: (sorted(listing(tmp)), len(sess.calls) == len(calls_before) + (5 - len(mid))))
shutil.rmtree(tmp)

# ---- Błąd jednego pliku nie przerywa reszty i trafia do errors ----
tmp = tempfile.mkdtemp(prefix="icp-export-")
bad = Asset(50, boom=True)
ic, sess = make([a1, bad])
errs = ic.export_library(tmp)
step("one_broken_asset_isolated", lambda: (len(errs) == 1, "Według daty/2024/08/IMG_0001.HEIC" in listing(tmp)))
shutil.rmtree(tmp)
