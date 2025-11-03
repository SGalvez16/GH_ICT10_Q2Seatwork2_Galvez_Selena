from pyscript import display
from js import document

def sample_function(e):

    fname = document.getElementById('text1').value
    lname = document.getElementById('text2').value

    sci = float(document.getElementById('text3').value) * 5
    eng = float(document.getElementById('text4').value) * 5
    math = float(document.getElementById('text5').value) * 5
    ict = float(document.getElementById('text6').value) * 2
    pe = float(document.getElementById('text7').value) * 1
    fil = float(document.getElementById('text8').value) * 3

    sci_units = 5
    eng_units = 5
    math_units = 5
    ict_units = 2
    pe_units = 1
    fil_units = 3

    gwa = (sci + eng + math + ict + pe + fil) / (sci_units + eng_units + math_units + ict_units + pe_units + fil_units)

    result = f"""
    Name: {fname} {lname}
    ----------------------
    Science: {sci}
    English: {eng}
    Math: {math}
    ICT: {ict}
    PE: {pe}
    Filipino: {fil}
    ----------------------
    Your final general weighted average is: {gwa:.2f}
    """

    document.getElementById('output').innerHTML = ""

    display(result, target='output')
