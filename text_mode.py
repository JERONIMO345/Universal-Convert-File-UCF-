import pypandoc
from tkinter import messagebox

def Main_Text(path_file_input, ss,path_file_output):
    try:
        # Convertir el archivo TXT a DOCX usando markdown como formato de entrada
        #pypandoc.convert_file(archivo_txt, 'pdf', format='markdown', outputfile=archivo_docx)
        pypandoc.convert_file(path_file_input, ss, format='md', outputfile= path_file_output) #En el parametro outputfile se pone la ruta de salida
        #Esta funcion es directamente compatible con los formatos de salida md(md), html(html), latex(latex), odt(odt), epub(epub), rtf(rtf), pdf(pdf), plain(txt)(plain), mediawiki(mediawiki), asciidoc(asciidoc), json(json), pptx(pptx), xml(docbook), dock(docx)
        print(f"Archivo convertido exitosamente")
        messagebox.showinfo("Successfully", "Successfully converted file ✅")
    except Exception as e:
        print(f"Error al convertir el archivo: {e}")
        messagebox.showerror("¡Error!", e)