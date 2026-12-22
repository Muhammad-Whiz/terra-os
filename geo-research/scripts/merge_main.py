from pypdf import PdfReader, PdfWriter

A4_W, A4_H = 595.28, 841.89

def normalize_page(page):
    w, h = float(page.mediabox.width), float(page.mediabox.height)
    if abs(w - A4_W) > 0.1 or abs(h - A4_H) > 0.1:
        page.scale_to(A4_W, A4_H)
    return page

def normalize_file(src, dst):
    reader = PdfReader(src)
    writer = PdfWriter()
    for p in reader.pages:
        writer.add_page(normalize_page(p))
    with open(dst, 'wb') as f:
        writer.write(f)

def merge(cover_pdf, body_pdf, output_pdf, title, subject):
    # 1. normalize the cover to exact A4 (body from ReportLab is already exact A4,
    #    and re-writing it via add_page would drop its outline, so keep it untouched)
    normalize_file(cover_pdf, '/tmp/_cover_a4.pdf')
    # 2. append with outline import (preserves bookmarks + page offsets)
    writer = PdfWriter()
    writer.append('/tmp/_cover_a4.pdf', import_outline=False)
    writer.append(body_pdf, import_outline=True)
    writer.add_metadata({'/Title': title, '/Author': 'Z.ai', '/Creator': 'Z.ai',
                         '/Subject': subject, '/Producer': 'http://z.ai'})
    with open(output_pdf, 'wb') as f:
        writer.write(f)
    n = len(PdfReader(output_pdf).pages)
    print('merged ->', output_pdf, '| pages:', n)

merge('/home/z/my-project/geo-research/build/cover_main.pdf',
      '/home/z/my-project/geo-research/build/main_body.pdf',
      '/home/z/my-project/geo-research/deliverables/Complete_Indonesian_Geography_Curriculum.pdf',
      'The Complete Geography Knowledge and University Curriculum',
      'A Comprehensive Study of Indonesian Geography Education, University Syllabi, Academic Subjects, Topics, Subtopics, and Advanced Geospatial Sciences')
