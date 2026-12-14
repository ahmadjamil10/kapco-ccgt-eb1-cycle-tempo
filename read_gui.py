"""
read_gui.py - list the input parameters stored in a Cycle-Tempo .gui model file.

Cycle-Tempo saves models in a binary format. This script finds every apparatus
(compressor, turbine, heat exchanger, ...) and prints the input parameters
saved with it, plus any gas compositions. Cycle-Tempo is not needed.

Note: .gui files store inputs only. Results are recalculated by Cycle-Tempo
when the model is run, so they are not in the file.

Usage:
    python read_gui.py path/to/model.gui
    python read_gui.py path/to/model.gui > inputs.txt

Example:
    python read_gui.py EB1_2018_case1_18C.gui
"""
import re
import struct
import sys

# Drawing/layout objects that carry no model data
SKIP = {
    "TSOPoint", "TSOPointList", "TFontInfo", "TResultsConnection", "TShowPipeResult",
    "TShowApparatusResult", "TDrawnNumber", "TTic", "TViewSettings", "TAxis",
    "TISOPropertyLine", "TProcesLine", "TProcDescrData", "TComplexGuideText",
    "TMediumPropertyGraph", "TTextDoc", "TSymbol", "TGraphPolyline", "TRowNo",
    "TQTDiagram", "TQTPolygon", "TBdb", "TPipe", "TCanvasDoc2", "TEnergySystem",
    "TFluidProp", "TSymbolTable", "TPipeLegend", "TCanvasStatus", "TPageData",
}
# Result-table templates: everything after the first one is settings, not apparatus
STOP = "TSystemDescription2"

RECORD = re.compile(rb"\[(.)\x00\x00\x00(T[A-Za-z0-9]+)", re.S)


def read_named_value(data, pos):
    """Read a length-prefixed name followed by an 8-byte float."""
    length = struct.unpack("<I", data[pos:pos + 4])[0]
    name = data[pos + 4:pos + 4 + length].decode("latin1").strip()
    value = struct.unpack("<d", data[pos + 4 + length:pos + 12 + length])[0]
    return name, value


def main(path):
    data = open(path, "rb").read()
    count = 0
    for m in RECORD.finditer(data):
        n = m.group(1)[0]
        cls = m.group(2)[:n].decode()
        after = m.start() + 5 + n
        if cls == STOP:
            break
        if cls == "TProperty":
            name, value = read_named_value(data, after + 4)
            print(f"    {name:<8} = {value:g}")
        elif cls == "TComponent":
            name, value = read_named_value(data, after + 4)
            print(f"    {name:<8} {value:g} mol %")
        elif cls not in SKIP:
            if cls not in ("TComposition", "TGasMixture", "TNonReaction"):
                count += 1
                print(f"\n[{count}] {cls[1:]}")
            elif cls == "TComposition":
                print("  composition:")
    print(f"\n{count} apparatus found in {path}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
