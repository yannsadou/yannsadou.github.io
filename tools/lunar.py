"""Homepage flight and LUNA-AEGIS case study templates."""
from html import escape

SVS_MOON = "https://svs.gsfc.nasa.gov/4720/"
NASA_POLE = "https://www.nasa.gov/image-detail/sp-mosaic-400m-grid1/"

def home_flight():
    return f''' 
<section class="flight" aria-labelledby="hero-title">
  <div class="flight-stage">
    <div class="flight-space" aria-hidden="true">
      <img src="assets/media/moon-rotation-poster.webp" width="1280" height="768" alt="" fetchpriority="high">
      <video data-moon-movie data-source="assets/media/moon-rotation.mp4"
        width="1280" height="768" muted playsinline loop preload="none"></video>
    </div>
    <div class="flight-scrim" aria-hidden="true"></div>
    <div class="wrap flight-content">
      <div class="flight-intro">
        <p class="eyebrow">Space systems engineer · PhD researcher</p>
        <h1 id="hero-title">Yann<br>Sadou.</h1>
        <p class="flight-role">Building the systems that make<br class="flight-desktop-break"> exploration possible.</p>
        <p class="flight-description">From cryogenic instruments at Caltech to resilient power systems for a future lunar base, I work on the engineering that turns ambitious space missions into something we can actually build.</p>
        <div class="actions">
          <a class="btn" href="#projects">Explore my work</a>
          <a class="btn outline" href="assets/documents/Yann-Sadou-CV.pdf" download>Download CV</a>
        </div>
        <p class="flight-affiliation">Politecnico di Milano · ASTRA group</p>
      </div>
    </div>
    <div class="wrap flight-footer">
      <a class="flight-scroll" href="#current"><span aria-hidden="true">↓</span> <b>Explore</b></a>
      <div class="flight-controls">
        <a class="flight-credit" href="{SVS_MOON}">Lunar globe · NASA SVS</a>
        <button type="button" class="flight-sky-toggle" data-moon-control hidden>Pause rotation</button>
      </div>
    </div>
  </div>
</section>
'''

def affiliations():
    schools = [
        ("logo-polimi", "Politecnico di Milano", "Current · Aerospace Engineering PhD"),
        ("logo-caltech", "Caltech", "Research · Experimental instrumentation"),
        ("logo-jpl", "NASA Jet Propulsion Laboratory", "Collaboration · Instrumentation"),
        ("logo-esa", "European Space Agency", "SEEDS XV · Mission design programme"),
        ("logo-supaero", "ISAE-SUPAERO", "Advanced Master · Space systems"),
        ("logo-ensam", "Arts et Métiers", "Engineering degree"),
        ("logo-upm", "Universidad Politécnica de Madrid", "MSc · Energy engineering"),
    ]
    blocks = []
    for image, name, role in schools:
        blocks.append(
            f'<li><div class="affiliation-logo"><img src="assets/media/{image}.webp" '
            f'alt="" loading="lazy" decoding="async"></div>'
            f'<strong>{escape(name)}</strong><small>{escape(role)}</small></li>'
        )
    return '''<aside class="affiliation-section" aria-label="Education and collaborations">
      <div class="wrap">
        <h2>Institutions and collaborations</h2>
        <ul class="affiliation-logos">''' + "".join(blocks) + "</ul></div></aside>"

def shadow_film():
    return '''
<section class="section luna-shadow" id="explorer" aria-labelledby="shadow-title">
  <div class="wrap luna-shadow-grid">
    <div>
      <p class="eyebrow">Illumination animation</p>
      <h2 id="shadow-title">A month of light<br> at <em>Connecting Ridge.</em></h2>
      <p>Near the south pole, the Sun skims the horizon. One ridge can stay in sunlight while the terrain below is in shadow. The duration of those dark stretches helps set the storage and firm generation a base needs.</p>
      <p>This clip follows January 2030 in a LUNA-AEGIS simulation. The orange arrow marks incoming sunlight. The dot marks a candidate solar mast.</p>
      <a href="#illumination">Read about the terrain and horizon model</a>
    </div>
    <figure class="luna-shadow-figure">
      <video controls playsinline preload="none" width="640" height="640" poster="assets/media/connecting-ridge-poster.webp" aria-label="Simulated January 2030 terrain shadows at Connecting Ridge">
        <source src="assets/media/connecting-ridge-illumination.mp4" type="video/mp4">
        <a href="assets/media/connecting-ridge-illumination.mp4">View the Connecting Ridge animation</a>
      </video>
      <figcaption>Connecting Ridge · January 2030 · LUNA-AEGIS terrain-shadow simulation</figcaption>
    </figure>
  </div>
</section>
'''

def horizon_plate():
    return '''
<figure class="luna-horizon">
  <button type="button" class="luna-photo-expand" data-gallery="lunar-technical" data-lightbox="assets/media/horizon-geometry.webp" data-lightbox-small="assets/media/horizon-geometry-mobile.webp" aria-label="Enlarge the horizon geometry diagram">
    <picture>
      <source media="(max-width: 700px)" srcset="assets/media/horizon-geometry-mobile.webp 1x">
      <img src="assets/media/horizon-geometry.webp" width="1920" height="468" loading="lazy" decoding="async" alt="Three panels show the terrain horizon, the local Sun and Earth directions, and the visible fraction of the Sun under terrain and Earth occultation.">
    </picture>
    <span aria-hidden="true">View diagram</span>
  </button>
  <figcaption>Horizon geometry from my research summary. The terrain horizon is fixed for a given mast position and height.</figcaption>
</figure>
'''

def ground_comparison():
    return '''
<div class="luna-crosscheck" data-luna-comparison>
  <div class="luna-crosscheck-head">
    <div><h4>Ground-level illumination cross-check</h4><p>1 January 2028 · 00:00 UTC</p></div>
    <div class="luna-switch" aria-label="Illumination comparison view" hidden>
      <button type="button" data-map="reference" aria-pressed="true" aria-controls="layer-reference">NASA reference</button>
      <button type="button" data-map="agreement" aria-pressed="false" aria-controls="layer-agreement">Pixel agreement</button>
    </div>
  </div>
  <div class="luna-crosscheck-plates">
    <figure data-layer="reference" id="layer-reference">
      <button type="button" class="luna-photo-expand" data-gallery="lunar-comparison" data-lightbox="assets/media/svs-reference.webp" aria-label="Enlarge the NASA reference map">
        <img src="assets/media/svs-reference.webp" width="870" height="870" loading="lazy" decoding="async" alt="NASA SVS sunlight and shadow near the lunar south pole at the reference instant.">
        <span aria-hidden="true">View map</span>
      </button>
      <figcaption><a href="https://svs.gsfc.nasa.gov/4930/">NASA SVS reference series</a></figcaption>
    </figure>
    <figure data-layer="agreement" id="layer-agreement">
      <button type="button" class="luna-photo-expand" data-gallery="lunar-comparison" data-lightbox="assets/media/svs-agreement.webp" aria-label="Enlarge the pixel agreement map">
        <img src="assets/media/svs-agreement.webp" width="870" height="870" loading="lazy" decoding="async" alt="Pixel comparison of NASA SVS and LUNA-AEGIS. Light pixels are lit in both and dark pixels are unlit in both. Blue and amber show disagreement.">
        <span aria-hidden="true">View map</span>
      </button>
      <figcaption class="luna-map-key"><span class="key-lit">Lit in both</span><span class="key-dark">Dark in both</span><span class="key-nasa">NASA only</span><span class="key-aegis">LUNA-AEGIS only</span></figcaption>
    </figure>
  </div>
</div>
'''

def research_case():
    return f'''
<section class="luna-hero" aria-labelledby="luna-title">
  <div class="luna-hero-image" aria-hidden="true">
    <img src="assets/media/moon-polar.webp" width="1200" height="1200" alt="" fetchpriority="high">
  </div>
  <div class="wrap luna-hero-content">
    <p class="luna-breadcrumb"><a href="projects.html">Selected work</a><span aria-hidden="true"> / </span>Doctoral research</p>
    <p class="eyebrow">Lunar surface power systems</p>
    <h1 id="luna-title">LUNA-AEGIS<span>.</span></h1>
    <p class="luna-hero-lede">How do you design a lunar base that keeps the lights on?</p>
    <p class="luna-hero-description">I’m building a model that looks at where a base should go, what it should run on, and how it can keep operating when equipment fails.</p>
    <div class="actions">
      <a href="#explorer" class="btn">Watch the illumination</a>
      <a href="#method" class="btn outline">Read the research method</a>
    </div>
    <p class="luna-hero-affiliation">Politecnico di Milano · ASTRA / DAER · Supervisor Prof. Michele Lavagna · ABB collaboration</p>
  </div>
</section>
<div class="luna-facts">
  <dl class="wrap">
    <div><dt>Candidate regions</dt><dd>13</dd></div>
    <div><dt>Mission horizon</dt><dd>20 years</dd></div>
    <div><dt>Illumination sampling</dt><dd>30 min</dd></div>
    <div><dt>Design objectives</dt><dd>5</dd></div>
  </dl>
</div>
<section class="luna-intro section" id="question">
  <div class="wrap">
    <div>
      <p class="eyebrow">The problem</p>
      <h2>Moving a panel can change the whole base.</h2>
    </div>
    <div>
      <p class="lede">Put a solar mast on a high ridge and it may see the Sun for longer. Move it away from the habitat and you also need a longer cable, a route that can actually be built, and a way to run the habitat if that cable fails.</p>
      <p>That’s what drew me to this PhD. A site with excellent illumination can still make for an awkward base. If I design the layout first and size the batteries later, I’ve already made choices that can dominate the answer. LUNA-AEGIS lets me test those choices together, from the terrain to the power supplied at the loads.</p>
    </div>
  </div>
</section>
{shadow_film()}
<section class="luna-method section" id="method" aria-labelledby="method-title">
  <span id="approach" aria-hidden="true"></span>
  <div class="wrap">
    <p class="eyebrow">Research method</p>
    <h2 id="method-title">From a ridge to a mission.</h2>
    <nav class="luna-jump" aria-label="Research methodology">
      <a href="#illumination">Illumination</a>
      <a href="#co-design">Co-design</a>
      <a href="#validation">Validation</a>
    </nav>
    <article class="luna-chapter" id="illumination">
      <div class="luna-chapter-text">
        <p class="eyebrow">Terrain and ephemerides</p>
        <h3>When does sunlight actually reach the array?</h3>
        <p>For each candidate solar site and mast height, I calculate the apparent terrain horizon along 1,440 bearings out to 150 km. A bump nearby can block sunlight just as decisively as a tall ridge far away.</p>
        <p>SPICE and DE440 give the Sun and Earth directions at each time step. I compare the solar disk against the terrain horizon to estimate the visible fraction, accounting for partial obstruction and eclipses. The result is a time series for each candidate mast location over 2028–2048, sampled every 30 minutes across 13 mast heights.</p>
        <p>That chronology matters. Two sites with similar annual illumination can have very different longest dark periods. Those dark periods set very different demands on storage and dispatch.</p>
      </div>
      <figure class="luna-photo luna-photo-polar">
        <button type="button" class="luna-photo-expand" aria-label="View the south-polar Moon render" data-gallery="lunar" data-lightbox="assets/media/moon-polar.webp"><img src="assets/media/moon-polar.webp" width="1200" height="1200" alt="The lunar globe tilted toward its south pole" loading="lazy" decoding="async"><span aria-hidden="true">View image</span></button>
        <figcaption>South-polar view from the LROC color mosaic. <a href="{SVS_MOON}">NASA Scientific Visualization Studio</a></figcaption>
      </figure>
      {horizon_plate()}
    </article>
    <article class="luna-chapter" id="co-design">
      <figure class="luna-photo luna-layout-plate">
        <button type="button" class="luna-photo-expand" aria-label="Enlarge the de Gerlache pilot layout" data-gallery="lunar-technical" data-lightbox="assets/media/de-gerlache-layout.webp">
          <img src="assets/media/de-gerlache-layout.webp" width="902" height="903" alt="Pilot de Gerlache–Kocher Massif layout with mast candidate points, the habitat, landing zone, ISRU plant, fission unit and surface routes." loading="lazy" decoding="async">
          <span aria-hidden="true">View map</span>
        </button>
        <figcaption>De Gerlache–Kocher Massif · One pilot layout. White lines show surface routes. Dots range from dark blue at 25% mean illumination to cream at 85%.</figcaption>
        <div class="luna-layout-key"><span>△ Solar mast</span><span>□ Habitat</span><span>◇ ISRU plant</span><span>⬡ Fission</span><span>○ Landing zone</span></div>
      </figure>
      <div class="luna-chapter-text">
        <p class="eyebrow">Architecture and multi-objective search</p>
        <h3>Choose the site and the hardware together.</h3>
        <p>Each design specifies a habitat and landing zone, solar mast locations and heights, a mix of generation and storage, and a distribution network. The model routes connections across terrain and checks whether the architecture can meet operational and siting constraints.</p>
        <p>I use <strong>NSGA-III</strong> to explore candidate architectures within each region. It keeps designs across a range of trade-offs, so a light system and a more resilient one can both stay in consideration. I particularly like seeing how much the settlement layout changes when I vary a single subsystem.</p>
        <dl class="luna-objectives">
          <div><dt>Installation mass</dt><dd>Power infrastructure to deploy</dd></div>
          <div><dt>Critical energy unserved</dt><dd>Tail risk under simulated disruptions</dd></div>
          <div><dt>Access from lunar orbit</dt><dd>Orbital Δv to reach the site</dd></div>
          <div><dt>Surface logistics</dt><dd>Transport effort in tonne-kilometres</dd></div>
          <div><dt>Expansion area</dt><dd>Contiguous usable land for growth</dd></div>
        </dl>
      </div>
    </article>
    <article class="luna-chapter luna-validation" id="validation">
      <div class="luna-chapter-text">
        <p class="eyebrow">Chronological simulation and robustness</p>
        <h3>Run the mission, then run it again with faults.</h3>
        <p>I replay promising designs across the mission horizon to see how sunlight, storage and growing demand interact. Full-mission scenarios vary the timing and severity of disruptions. Some power systems that look similar in nominal operation behave very differently during long outages.</p>
        <p>I track <strong>critical energy unserved</strong> and use <strong>CVaR at 95%</strong> to summarize the average deficit in the worst 5% of scenarios. This makes the consequences of rare, difficult operating periods visible in the design trades.</p>
      </div>
      <ol class="luna-pipeline">
        <li><strong>Screen candidate architectures</strong><span>Check feasibility and retain a diverse set of trade-offs.</span></li>
        <li><strong>Replay nominal operation</strong><span>Simulate the complete mission, including changes in demand.</span></li>
        <li><strong>Stress-test selected designs</strong><span>Compare tail risk across up to 3,000 full-mission scenarios per selected design.</span></li>
      </ol>
      <div class="luna-validation-plate">
        <p>I cross-checked the ground-level shadow model against nine NASA SVS frames. Agreement ranged from 96.4–99.0% overall and 99.4–99.9% away from shadow edges. Both models use LOLA terrain. This comparison checks ground-level consistency.</p>
        {ground_comparison()}
      </div>
    </article>
  </div>
</section>
<section class="luna-end section" id="pilot">
  <div class="wrap">
    <p class="eyebrow">Research in progress</p>
    <h2>What makes a base worth building?</h2>
    <p class="lede">I’m using the pilot study to see which design choices hold up across different regions, operating assumptions and faults. The outcome I’m after is a set of designs whose trade-offs engineers can trace back to the terrain, the power system and the mission assumptions.</p>
    <div class="actions"><a class="btn" href="research.html">Research and publications</a><a class="btn outline" href="index.html#contact">Get in touch</a></div>
  </div>
</section>
'''
