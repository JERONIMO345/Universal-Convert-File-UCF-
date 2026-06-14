import botones
import formatos


def ActivateButtonsModeImage():
    global btn1
    global btn2
    global btn3
    global btn4
    btn1 = botones.CreateButtonFormat(formatos.formatos[0], SelectFormat, 10, 170, 1)
    btn2 = botones.CreateButtonFormat(formatos.formatos[1], SelectFormat, 10, 210, 2)
    btn3 = botones.CreateButton(formatos.formatos[2], (), 10, 250)
    btn4 = botones.CreateButton(formatos.formatos[3], (), 10, 290)
    btn5 = botones.CreateButton(formatos.formatos[4], (), 10, 330)
    btn6 = botones.CreateButton(formatos.formatos[5], (), 10, 370)
    btn7 = botones.CreateButton(formatos.formatos[6], (), 10, 410)

    btn8 = botones.CreateButton(formatos.formatos[7], (), 130, 170)
    btn9 = botones.CreateButton(formatos.formatos[8], (), 130, 210)
    btn10 = botones.CreateButton(formatos.formatos[9], (), 130, 250)
    btn11 = botones.CreateButton(formatos.formatos[10], (), 130, 290)
    btn12 = botones.CreateButton(formatos.formatos[11], (), 130, 330)
    btn13 = botones.CreateButton(formatos.formatos[12], (), 130, 370)
    btn14 = botones.CreateButton(formatos.formatos[13], (), 130, 410)

    btn15 = botones.CreateButton(formatos.formatos[14], (), 250, 170)
    btn16 = botones.CreateButton(formatos.formatos[15], (), 250, 210)
    btn17 = botones.CreateButton(formatos.formatos[16], (), 250, 250)
    btn18 = botones.CreateButton(formatos.formatos[17], (), 250, 290)
    btn19 = botones.CreateButton(formatos.formatos[18], (), 250, 330)

def SelectFormat():
    print()