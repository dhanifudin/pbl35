// Gaya Typst untuk SOP Milestone 3: rata kiri, jarak baris dan jarak antarbagian lebih lega.
#let primary = rgb("#0f5f4c")
#let accent = rgb("#c65a2e")
#let light = rgb("#e9f3ef")
#let border-c = rgb("#c3d8cf")
#let ink = rgb("#1c2420")
#let muted = rgb("#5d6b65")
#let fonts = ("Carlito", "Liberation Sans")

#let conf(title: "", lang: "id", doc) = {
  set document(title: title)
  set page(
    paper: "a4",
    margin: (x: 2.4cm, top: 2.4cm, bottom: 2.2cm),
    header: context {
      if counter(page).get().first() > 1 {
        set text(size: 9pt, fill: muted)
        h(1fr)
        title
        v(-4pt)
        line(length: 100%, stroke: 0.5pt + border-c)
      }
    },
    footer: context {
      set text(size: 9pt, fill: muted)
      h(1fr)
      counter(page).display()
    },
  )
  set text(font: fonts, size: 11.25pt, lang: lang, fill: ink, hyphenate: false)
  set par(justify: false, leading: 0.78em, spacing: 1.1em)
  show heading: set text(fill: primary, weight: "bold")
  show heading: set par(leading: 0.55em)
  show heading.where(level: 1): set text(size: 20pt)
  show heading.where(level: 1): set block(above: 0pt, below: 1em)
  show heading.where(level: 2): set text(size: 14.5pt)
  show heading.where(level: 2): set block(above: 1.6em, below: 0.9em)
  show heading.where(level: 3): set text(size: 12.5pt)
  show heading.where(level: 3): set block(above: 1.5em, below: 0.8em)
  show raw: set text(font: ("DejaVu Sans Mono", "Liberation Mono"), size: 9.5pt)
  show link: set text(fill: primary)
  set table(
    inset: (x: 8pt, y: 6pt),
    align: left + top,
    stroke: 0.5pt + border-c,
    fill: (_, y) => if y == 0 { light } else { none },
  )
  show table.cell.where(y: 0): set text(weight: "bold")
  show table: set text(size: 10.5pt)
  show table: set par(leading: 0.65em)
  // tabel tidak dipotong antar halaman (semua tabel pendek)
  show figure: set block(breakable: false, above: 1em, below: 1.3em)
  set list(indent: 0.4em, body-indent: 0.6em, spacing: 0.85em)
  set enum(indent: 0.4em, body-indent: 0.6em, spacing: 0.85em)
  doc
}

#let horizontalrule = line(length: 100%, stroke: 0.6pt + border-c)
