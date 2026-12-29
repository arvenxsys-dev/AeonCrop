"""Segunda imagen satelital (Mapbox) para acercar más: la clave es de la persona, nunca va en el código."""
import geo


def test_nivel_mas_fino_de_cada_capa():
    assert geo.sat_max_zoom("sat") == geo.SAT_MAX_ZOOM
    assert geo.sat_max_zoom("mbx") == geo.MBX_MAX_ZOOM > geo.SAT_MAX_ZOOM


def test_el_codigo_no_trae_ninguna_clave():
    assert "pk." not in geo.MBX_URL and "{key}" in geo.MBX_URL
    assert geo.LAYERS["mbx"][1] != geo.LAYERS["sat"][1]          # carpeta de caché propia


def test_la_clave_se_lee_de_los_ajustes_y_viaja_solo_a_mapbox(tmp_path, monkeypatch):
    import platform_utils as P
    monkeypatch.setattr(P, "_global_path", lambda: str(tmp_path / "g.json"))
    P.reset_global_cache()
    assert geo.mapbox_key() == ""
    P.global_set("mapbox_key", "  pk.abc  ")
    assert geo.mapbox_key() == "pk.abc"
    visto = {}

    class R:
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def read(self): return b"x"

    def falso(req, timeout=0, context=None):
        visto["url"] = req.full_url
        return R()
    monkeypatch.setattr(geo.urllib.request, "urlopen", falso)
    monkeypatch.setattr(geo, "data_subdir", lambda *a: str(tmp_path))
    assert geo.fetch_tile(19, 1, 2, "mbx")
    assert visto["url"].startswith("https://api.mapbox.com/") and "access_token=pk.abc" in visto["url"]
    visto.clear()
    assert geo.fetch_tile(18, 1, 3, "sat")
    assert "pk.abc" not in visto["url"]                            # Esri nunca recibe la clave
    P.reset_global_cache()
