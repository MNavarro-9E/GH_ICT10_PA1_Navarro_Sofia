# working with sets
from pyscript import display # pyright: ignore[reportMissingImports]

commArts = {"Ramos", "Precones", "Banaag", "Enriquez", "Rufo"}
SocSci = {"Ramos", "Ledesma", "Enriquez", "Rufo", "De Mata"}
both = commArts.intersection(SocSci)
display(f"The following students attend both Communication Arts and Social Science: {both}", target="output")
display(f"The students who attend Communication Arts are {commArts}", target="output")
display(f"The students who attend Social Science are {SocSci}", target="output")
display(f"Students who attend ONLY one of these clubes are {commArts ^ SocSci}", target="output")














