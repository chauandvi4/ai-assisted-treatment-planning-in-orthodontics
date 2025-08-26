from typing import Union, Dict, Any

from langdetect import detect


def detect_lang(output: str, context) -> Union[bool, float, Dict[str, Any]]:
    config = context.get('config', {})
    expected_lang = config.get('lang')

    if not expected_lang:
        raise Exception('\'lang\' parameter is missing')

    return detect(output) == expected_lang


if __name__ == '__main__':
    print(detect("""


**Problemliste**

Based on the information provided, here is a possible problems list in German:


Please note that this is just one possible interpretation of the problems based on the provided information. A detailed analysis and diagnosis by a qualified orthodontist would be necessary to accurately identify the specific issues and develop an appropriate treatment plan.

1. Skelettale Klasse III (ANB-3,1°, Wits -6,3mm) mit Schuld im Oberkiefer
2. Laterognathie nach links: 0,9mm (OK zum UK)
3. Asymmetrischer Normkiefer, post. asymmetrisches Schmalkiefer
4. Transversale Kompensationskurve ausgeprägt, apikale Basis Infraokklusion 42-32Dent.
5. Leichter frontaler Engstand mit Platzmangel von links -0,6mm und rechts -0,3 mm (Sagittaler Symmetrievergleich: 46 um +0,6 mm mesial gewandert)
6. Wechselgebiss: Stützzonen sind re. um +0,4 mm, li. um +1 mm.
7. Diskrepanz ohne Inklinationskorrektur: OK re: -6,4 mm, li: -5,5 mm; UK re: -1,2 mm, li: +1,7 mm
8. Therapiezielpunkt: Klasse III-Beeinflussung durch UK-WT-Hemmung?
"""))
