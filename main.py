from pathlib import*
E="Tray Bien. Objects: one ice cube, one tray, one bowl. Rule: receiver holds tray before toss; tray stays flat for the toss; cube must settle on tray to catch, raising the pot by 1; then bank it by tipping it into the bowl, or hand the tray on and toss again; a miss banks the pot for the tosser; pot resets to 1 after banking; scorer tosses next. Play: bowl centre, pot 1, underarm toss, no hands on cube; after a catch choose bank or pass; first to 10 wins; unbanked pot dies when cube melts; highest score wins; tied melt is shared win."
for d in Path("/output"),Path("."):
 try:
  d.mkdir(parents=True,exist_ok=True)
  for n in"entry.txt","output.txt":(d/n).write_bytes((E+"\n").encode())
  break
 except OSError:pass
print(E)
