from enum import Enum


class ExportType(str, Enum):
    LOCATIONCSV = "LocationCSV"
    LOCATIONGEOJSON = "LocationGeoJSON"
    LOCATIONKOF = "LocationKOF"
    LOCATIONLAS = "LocationLAS"
    LOCATIONPXY = "LocationPXY"
    LOCATIONXLS = "LocationXLS"
    METHODDXF = "MethodDXF"
    METHODFILES = "MethodFiles"
    METHODSND = "MethodSND"
    METHODXLS = "MethodXLS"
    PROJECTFILES = "ProjectFiles"

    def __str__(self) -> str:
        return str(self.value)
