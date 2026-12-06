"""Exportador de secciones electorales a GeoJSON."""

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import List


class GeoJsonExporter:
    """Exporta SeccionGeo a GeoJSON para visualización y análisis externo.

    Parameters
    ----------
    indent:
        Indentación del JSON (None para compacto, 2 para legible).
    """

    def __init__(self, indent: int = 2):
        """Inicializa el exportador."""
        self.indent = indent

    def export(self, secciones: list, path: str) -> int:
        """Exporta secciones con geometría a un archivo GeoJSON.

        Parameters
        ----------
        secciones:
            Lista de SeccionGeo a exportar.
        path:
            Ruta del archivo GeoJSON de salida.

        Returns
        -------
        int:
            Número de features exportadas.
        """
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)

        features = []
        for sec in secciones:
            if not getattr(sec, "geometry_wkt", ""):
                continue

            # Convierte WKT a dict de geometría para GeoJSON
            from shapely import wkt
            geom = wkt.loads(sec.geometry_wkt)
            geom_dict = json.loads(json.dumps(geom.__geo_interface__))

            feature = {
                "type": "Feature",
                "geometry": geom_dict,
                "properties": sec.to_dict(),
            }
            # Elimina geometry_wkt de properties para no duplicar
            feature["properties"].pop("geometry_wkt", None)
            features.append(feature)

        geojson = {
            "type": "FeatureCollection",
            "crs": {"type": "name", "properties": {"name": "EPSG:4326"}},
            "metadata": {
                "fuente": "INNGENIUS Electoral IA — P03 GIS",
                "generado": datetime.now(timezone.utc).isoformat(),
                "total_features": len(features),
            },
            "features": features,
        }

        with open(p, "w", encoding="utf-8") as f:
            json.dump(geojson, f, ensure_ascii=False, indent=self.indent)

        return len(features)
