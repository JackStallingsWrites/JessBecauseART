"""Generates the static pages so the header and menu stay identical everywhere.
Run: python3 _build/make_pages.py   (writes the .html files into the site root)"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400'
         '&family=Young+Serif&display=swap" rel="stylesheet">')

MENU = """
<header class="site-head">
  <a class="wordmark" href="/"><img src="/images/jessbecauseart-wordmark.png" alt="Jess Because Art: Jessica Era Martin" width="946" height="150"></a>
  <button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="menu">
    <span></span><span></span><span></span>
  </button>
</header>
<nav class="menu" id="menu" aria-label="Site" data-open="false">
  <button class="menu-close" type="button" aria-label="Close menu">&times;</button>
  <ul>
    <li><a href="/portfolio">Portfolio</a></li>
    <li><a href="/cv">CV</a></li>
    <li><a href="/future-projects">Future projects</a></li>
  </ul>
  <p class="menu-note">Poems are sent by request only, by email or on paper.
  <a href="mailto:jess@jessbecauseart.com?subject=Poems">Ask for them</a>.</p>
</nav>
"""


def page(slug, title, body, body_class="", scripts=("site.js",), desc=""):
    s = "".join(f'<script src="/{x}" defer></script>' for x in scripts)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc or 'Jessica Era Martin: painter, poet and book artist in Charlotte, North Carolina.'}">
{FONTS}
<link rel="stylesheet" href="/styles.css">
<link rel="icon" href="/images/favicon.png">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc or 'Jessica Era Martin: painter, poet and book artist in Charlotte, North Carolina.'}">
<meta property="og:image" content="https://jessbecauseart.com/images/petey-share.jpg">
<meta property="og:url" content="https://jessbecauseart.com/{'' if slug=='index' else slug}">
<meta name="twitter:card" content="summary_large_image">
{s}
</head>
<body class="{body_class}">
{MENU}
{body}
</body>
</html>
"""
    (ROOT / f"{slug}.html").write_text(html)


# ---------- Home ----------
page("index", "Jessica Era Martin", """
<main>
  <h1 class="sr-only">Jessica Era Martin: Jess Because Art</h1>
  <div>
    <div class="petey">
      <img src="/images/petey-sketch.jpg" alt="Petey the cat, drawn by Jessica in magenta marker on her whiteboard" width="380" height="380">
      <a class="bellybutton" href="/page-69" aria-label="Press Petey's bellybutton" data-say="Woo-hoo!">
        <svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 12 C78 10 92 34 88 56 C84 80 60 92 40 86 C18 80 8 58 14 38 C20 20 40 10 58 14"/></svg>
      </a>
    </div>
    <p class="petey-hint">Press Petey's bellybutton to choose your own adventure. Or open the menu, top right.</p>
  </div>
</main>
""", body_class="home")

# ---------- Page 69 ----------
page("page-69", "Page 69 | Jessica Era Martin", """
<main class="book">
  <h1 class="sr-only">Page 69</h1>
  <p>You pressed Petey's bellybutton. Petey is not sorry, and neither are you.</p>
  <p>Before you stands a painter, a poet and a binder of books. Choose where to go.</p>
  <nav class="choices" aria-label="Choose a page">
    <a class="choice" href="/portfolio"><span class="choice-title">Portfolio</span><span class="choice-line">See the paintings, drawings and prints. Turn to page 12.</span></a>
    <a class="choice" href="/cv"><span class="choice-title">CV</span><span class="choice-line">Where the work has hung. Turn to page 31.</span></a>
    <a class="choice" href="/future-projects"><span class="choice-title">Future projects</span><span class="choice-line">What she's making next. Turn to page 47.</span></a>
  </nav>
  <p class="folio">69</p>
</main>
""")

# ---------- Portfolio ----------
page("portfolio", "Portfolio | Jessica Era Martin", """
<main class="page">
  <h1>Portfolio</h1>
  <ul class="section-nav">
    <li><a href="#series">A series of four</a></li>
    <li><a href="#paintings">Paintings</a></li>
    <li><a href="#figure">Figure drawing</a></li>
    <li><a href="#watercolor">Watercolor</a></li>
    <li><a href="#drawings">Pencil and ink</a></li>
    <li><a href="#prints">Prints</a></li>
    <li><a href="#collage">Collage and book art</a></li>
  </ul>
  <div id="portfolio"></div>
  <p class="folio">12</p>
</main>
<dialog class="lightbox" id="lightbox" aria-label="Enlarged image">
  <button class="close" type="button" aria-label="Close">&times;</button>
  <button class="nav prev" type="button" aria-label="Previous piece">&#8249;</button>
  <button class="nav next" type="button" aria-label="Next piece">&#8250;</button>
  <img alt="">
  <p></p>
</dialog>
""", scripts=("works.js", "site.js"))

# ---------- CV ----------
page("cv", "CV | Jessica Era Martin", """
<main class="page cv-page"><div class="prose">
  <h1>CV</h1>
  <p class="cv-tagline">Painter. Poet. Bookbinder. Chess teacher.</p>
  <p class="lede">Jessica Era Martin lives and works in Charlotte, North Carolina.</p>

  <h2>Education</h2>
  <p>MFA, Creative Writing (Poetry), Queens University of Charlotte, 2021</p>

  <h2>Exhibitions</h2>
  <dl class="cv-year"><dt>2026</dt>
    <dd><em>Free For All</em>, Hart Witzen Gallery, Charlotte</dd>
    <dd>Blue Goose juried exhibition, third place</dd>
    <dd>Queen City Art</dd></dl>
  <dl class="cv-year"><dt>2023</dt>
    <dd><em>Ode to the Figure</em>, group exhibition of figure work by Carolinas artists</dd></dl>
  <dl class="cv-year"><dt>2018</dt>
    <dd><em>Free For All</em>, Hart Witzen Gallery, Charlotte</dd></dl>
  <dl class="cv-year"><dt>2017–20</dt>
    <dd>C3 Lab, Charlotte: studio artist; large-scale work in gallery shows</dd></dl>
  <dl class="cv-year"><dt>2017</dt>
    <dd>ArtFields, Lake City, SC: <em>Pick Up the Phone</em></dd></dl>
  <dl class="cv-year"><dt>2016</dt>
    <dd>Gallery 22: photography and poetry collages</dd>
    <dd><a href="https://jprescott8.wixsite.com/jeramartin/holocaust-family-project"><em>Holocaust Family Project</em></a>, part one: a recorded conversation with her uncle George Evers, a survivor of Auschwitz and Buchenwald</dd></dl>

  <h2>Public installations</h2>
  <ul class="cv-list">
    <li>Poetry on the exterior of C3 Lab, with Historic South End, Charlotte</li>
    <li>Charlotte Poetry Stop, a rotating exhibit of poems around the city</li>
  </ul>

  <h2>Awards</h2>
  <ul class="cv-list">
    <li>Third place, Blue Goose juried exhibition, 2026</li>
    <li>Honorable Mention, North Carolina state poetry contest, 2022</li>
  </ul>

  <h2>Publications</h2>
  <h3>Poetry</h3>
  <ul class="cv-list">
    <li><a href="https://pooryorickjournal.com/martin-lead/">“Lead: Three Poems”</a>, <em>Poor Yorick</em>, 2021</li>
    <li>Also in <em>Vital Sparks</em> and <em>Sheepshead Review</em></li>
  </ul>
  <h3>Books</h3>
  <ul class="cv-list">
    <li><em>Chess Openings for Beginners</em>, Callisto, 2022</li>
    <li><em>Learn to Play Chess</em>, CICO Books, 2021 (first published as <em>My First Chess Book</em>, 2014)</li>
    <li><em>How to Play Chess for Kids</em>, Callisto Kids, 2019</li>
    <li><em>Chess Strategy for Beginners</em>, Callisto</li>
  </ul>

  <h2>Book arts</h2>
  <p>Zines and hand bookbinding, ongoing</p>

  <h2>Teaching and community</h2>
  <ul class="cv-list">
    <li>Founder, Over the Chessboard, 2008 to present</li>
    <li>Chess instructor for more than 20 years; coached teams in three states to state and national championships</li>
    <li>Former Vice President of Scholastic Chess, North Carolina Chess Association</li>
  </ul>
</div>
  <aside class="cv-art" aria-label="Work from the portfolio">
    <figure><img src="/images/jess-at-the-wall.jpg" alt="Jessica in a pink dress beside her paintings on a gallery wall"><figcaption>Jessica with her paintings</figcaption></figure>
    <figure><a href="/portfolio#figure"><img src="/images/figure/figure-blue-orange.jpg" alt="Watercolor figure seen from behind in blue, orange and yellow"></a><figcaption>Figure drawing</figcaption></figure>
    <figure><a href="/portfolio#prints"><img src="/images/prints/make-art.jpg" alt="Yellow and purple relief print reading Make Art Not War"></a><figcaption>Relief print</figcaption></figure>
  </aside>
  <p class="folio">31</p>
</main>
""")

# ---------- Project ----------
page("future-projects", "Future projects | Jessica Era Martin", """
<main class="page">
  <h1>Future projects</h1>
  <div class="project-hero">
    <img src="/images/collage/frankenstein-page.jpg" alt="Altered book page from Frankenstein covered in crayon color">
    <div class="prose">
      <h2 style="margin-top:0">Illustrating the memoir</h2>
      <p class="lede">A finished memoir in poems and prose, rebuilt by hand into a bound, collaged, illustrated book that can live in both the art world and the literary world.</p>
      <p>The book joins four practices she already works in: painting and drawing, poetry and prose, collage, and hand bookbinding. See <a href="/portfolio#collage">collage and book art</a> in the portfolio.</p>
      <h3>Where it begins</h3>
      <p><a href="https://jprescott8.wixsite.com/jeramartin/holocaust-family-project"><em>Holocaust Family Project</em></a> (2016). Jessica met her uncle George Evers, a survivor of Auschwitz and Buchenwald, for the first time in 2016 and recorded a 45-minute conversation with him, titled <em>Luck, Pure Unadulterated Luck</em>. It was the first part of an exhibit.</p>
      <p><a href="https://pooryorickjournal.com/martin-lead/">“Lead: Three Poems”</a> in <em>Poor Yorick</em> (2021): a marriage ending, and a family's home poisoned with lead.</p>
    </div>
  </div>

  <section class="her-words">
    <video controls playsinline preload="metadata" poster="/images/jess-why-the-residency-poster.jpg" width="540" height="960">
      <source src="/images/jess-why-the-residency.mp4" type="video/mp4">
      <track kind="captions" src="/images/jess-why-the-residency.vtt" srclang="en" label="English" default>
    </video>
    <div class="prose">
      <h2>In her words</h2>
      <blockquote class="pull">“…to make an entire book that is publishable in both the art world and the literary world.”</blockquote>
      <p>Jessica at the whiteboard in December 2026, sketching this website and the book behind it.</p>
    </div>
  </section>

  <h2>Also ahead</h2>
  <ul class="ahead">
    <li>
      <p class="when">Spring 2027, fingers crossed</p>
      <h3>Goodyear Arts residency</h3>
      <p>Six weeks in a private studio in Charlotte to build the memoir into a book, with a public showcase at the end.</p>
    </li>
    <li>
      <p class="when">Starting this winter</p>
      <h3>A Winter Walk with Thoreau</h3>
      <p>Seven weeks at Camp North End with <a href="https://jackstallings.com">Taste &amp; See Jack</a>, reading Thoreau's <em>The Journal: 1837–1861</em> (NYRB Classics). Journaling, walking, and an open circle for conversation. Day and time to be announced.</p>
    </li>
    <li>
      <p class="when">Thursdays, 6–8 PM</p>
      <h3>Plaza Midwood Chess Club</h3>
      <p>Casual games for adults, every level welcome, at The Common Market, 2007 Commonwealth Avenue. <a href="https://www.charlotteonthecheap.com/plaza-midwood-chess-club">Details</a></p>
    </li>
    <li>
      <p class="when">Year round</p>
      <h3>Over the Chessboard</h3>
      <p>Lessons, clubs, tournaments and summer camps for players of every level. <a href="https://overthechessboard.com">overthechessboard.com</a></p>
    </li>
  </ul>
  <p class="folio">47</p>
</main>
""")

print("pages written")
