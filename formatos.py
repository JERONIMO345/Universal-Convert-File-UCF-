
formatos_imagen = ["BMP(.bmp)",
            "BMP(.dib)",
            "EPS(.eps)",
            "GIF(.gif)",
            "ICO(.ico)",
            "JPEG(.jpeg)",
            "JPEG 2000(.jp2)",
            "JPG(.jpg)",
            "PCX(.pcx)",
            "PNG(.png)",
            "PPM(.ppm)",
            "PPM(.pgm)",
            "PPM(.pbm)",
            "PPM(.pnm)",
            "SGI(.rgb)",
            "TGA(.tga)",
            "TIFF(.tiff)",
            "TIFF(.tif)",
            "WEBP(.webp)",
            "XBM(.xbm)",
            ]

formatos_texto = {"Markdown(.md)": "md",
                  "HTML(.html)": "html",
                  "LaTeX(.tex)": "latex",
                  "DocBook(.xml)": "docbook",
                  "Word(.dock)": "docx",
                  "OpenOficce/LibreOffice(.odt)": "odt",
                  "EPUB(.epub)": "epub",
                  "RTF(.rtf)": "rtf",
                  "PDF(.pdf)": "pdf",
                  "PlainText(.txt)": "plain",
                  "MediaWiki(.wiki)": "mediawiki",
                  "AsciiDoc(.adoc)": "asciidoc",
                  "AsciiDoc(.asc)": "asciidoc",
                  "AsciiDoc(.asciidoc)": "asciidoc",
                  "JSON(.json)": "json",
                  "PowerPoint(.pptx)": "pptx"
}

formatos_audio = [
    "WAV(.wav)",
    "MP3(.mp3)",
    "OGG(.ogg)",
    "FLAC(.flac)",
    "AIFF(.aiff)",
    "M4A(.m4a)",
    "OPUS(.opus)",
                  ]

formatos_video = [
    "AVI(.avi)",
    "MP4(.mp4)",
    "MOV(.mov)",
    "MKV(.mkv)",
    "FLV(.flv)",
    "WebM(.webm)",
    "ASF(.asf)",
    "3GP(.3gp)",
    "MPEG(.mpg)",
    "MPEG(.mpeg)",
    "WMV(.wmv)",
    "TS(.ts)",
    "GIF(.gif)",
    "SWF(.swf)",
    "VOB(.vob)",
    "F4V(.f4v)",
    "M2TS(.m2ts)",
    "MTS(.mts)",
    "MPG(.mpg)",
    "MP3(.mp3)",
    "M4V(.m4v)",
    "FLAC(.flac)",
    "NUT(.nut)"
]

all_formats = [formatos_imagen, formatos_texto, formatos_audio, formatos_video, ""]
#print(len(formatos))

mode = 0

print(formatos_texto["Markdown(.md)"])
print(formatos_texto.keys())

"""for i in range(19):
    crter = formatos_imagen[i].find(".")
    print(formatos_imagen[i][crter:-1])"""