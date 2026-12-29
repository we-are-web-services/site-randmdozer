# Page wording, as on the old site. Loaded by build-pages.py.

# ---------- home ----------
pages['home'] = (
  HERO(S + '480520761_1112277067364071_5656826100741415974_n.jpg', 'Premium Land Grading Services in Goliad, TX ' + Y('for Over 40 Years'),
       'Partner With the Pros for Your Land Maintenance Project', extra='rmd-hero-home')
  + SECTION(MEDIA_TEXT(
      P('Don’t Tackle Your Land Clearing Project Alone', klass='rmd-kicker')
      + H(2, 'Book Professional Bulldozer Services in Goliad, TX or Surrounding Areas')
      + P('<a href="/land-grading/">Land clearing</a> is a tough job that should be handled by professionals with the proper tools, like R&amp;M Dozer Service, LLC. Our crew has over 40 years of combined experience providing land clearing services in Goliad, TX and the surrounding areas, and we’d be honored to handle your project. Regardless of the size or scope of your job, we’ll get it done – and exceed your expectations in the process.')
      + P(f'Call <a href="{PHONE}">(361) 212-7252</a> today to speak with a land clearing contractor. We’ll be glad to give you a free estimate.'),
      VIDEO(U + '2026/10/Video.mov', POSTER)) + SERVICE_CARDS)
  + SECTION(MEDIA_TEXT(
      H(2, 'Find out what we can do for your property')
      + P('Here at R&amp;M Dozer Service, we provide a wide range of land clearing services in Goliad, TX and surrounding areas. You can depend on us for:')
      + UL(['Bulldozer Services', '<a href="/brush-clearing/">Brush Clearing Services</a>', '<a href="/land-grading/">Ground Leveling Services</a>',
            '<a href="/fence-line-clearing/">Fence Line Clearing Services</a>', '<a href="/pond-lakes/">Pond and Lake Installation Services</a>'])
      + P('We can bring out the best in your property by relying on our heavy equipment and quality of work. Contact us now to arrange for efficient bulldozer services.')
      + BTN('Contact Us', '/contact/'),
      VIDEO(U + '2026/08/Road_-compressed.mp4', POSTER, loop=True), media_first=True))
  + REVIEWS
  + SPLIT(P('Looking To Install a Pond, Fence or Building Pad?', klass='rmd-kicker') + H(2, 'Leave the Land Clearing to R&amp;M Dozer Service'),
          S + 'R-M-Dozer-Service-LLC-homeimage6-1152w.webp', 'Dozer on a job site')
  + SECTION(H(2, 'Prepare for Your New Construction Project', True)
      + P('Are You Planning to Add a Barn, Shed or House to Your Property? Rely on R&amp;M Dozer Service for <a href="/land-grading/">Land Grading</a> in the Goliad, TX and Surrounding Areas. We Can Clear and Level Your Land to Make a Flat Space for a Building Pad. And Once That Initial Step Is Complete, Your Project Will Be Off to a Good Start.', True)
      + BTN('Reach Out To Get An Estimate', '/contact/', True))
)

# ---------- services ----------
pages['services'] = (
  HERO(S + 'R-MDozerService-LLCImg284629.jpg', 'Professional Land Clearing and Grading in ' + Y('Goliad, TX'))
  + SECTION(P('Our Services', True, 'rmd-kicker') + P('At R&amp;M Dozer Service, we bring over 40 years of combined experience to every project, big or small. We are your trusted local experts for a wide range of land management and excavation services. Using top-tier equipment and a commitment to excellence, we prepare your property for its next chapter.', True)
      + H(2, 'Comprehensive Land Management Solutions', True) + SERVICE_CARDS)
  + SECTION(H(2, 'Trusted By Landowners Across Texas', True)
      + P('With deep roots in the Goliad community, R&amp;M Dozer Service has built a reputation for reliability, quality, and getting the job done right the first time.', True)
      + GRID([CARD(t, P(x, True)) for t, x in [
          ('40+ Years of Combined Experience', 'Our crew has the knowledge to tackle any challenge.'),
          ('Locally Owned &amp; Operated', 'We are proud to serve our neighbors in Goliad, Victoria, and the surrounding areas.'),
          ('Free, No-Hassle Estimates', 'We provide transparent and competitive pricing with no surprises.'),
          ('Commitment to Quality', 'We exceed expectations and stand behind the quality of our work on every single project.')]]), True)
  + REVIEWS
  + SECTION(H(2, 'Ready to Start Your Project?', True)
      + P('No matter the size or scope of your land clearing needs, R&amp;M Dozer Service has the expertise and equipment to get the job done right.', True)
      + BTN('Request a Quote', '/contact/', True))
)

CALL = BTN('Call For Free Estimate', PHONE, True)

# ---------- land clearing ----------
pages['land-clearing'] = (
  HERO(U + '2025/10/494973674_1169318754993235_8912477651340720091_n.webp', 'Land Clearing and Lot Clearing in ' + Y('Goliad, TX'),
       'Start Your Project on Solid Ground with R&amp;M Dozer Service, LLC')
  + SECTION(MEDIA_TEXT(H(2, 'Clear the Way for Your Next Project')
      + P('Whether you’re preparing for new construction, reclaiming pastureland, or cleaning up a residential lot, R&amp;M Dozer Service, LLC provides professional land clearing and lot clearing services in Goliad, TX and the surrounding areas.')
      + P('Our team uses heavy-duty dozers, excavators, and root rakes to remove trees, brush, stumps, and debris quickly and efficiently. From small residential lots to large rural tracts, we make your land ready for whatever comes next — safely, cleanly, and cost-effectively.'),
      IMG(U + '2025/10/97101406_138644684420115_481345622041952256_n.webp', 'Land clearing project by R&M Dozer Service in Goliad, TX')))
  + SECTION(H(2, 'Benefits of Land &amp; Lot Clearing', True) + GRID([CARD(t, P(x, True)) for t, x in [
      ('Prepare for Construction or Development', 'Get your site ready for driveways, home foundations, barns, or other structures.'),
      ('Improve Drainage &amp; Accessibility', 'Clearing uneven or overgrown terrain allows for better water flow and easier access for vehicles and equipment.'),
      ('Prevent Fire Hazards', 'Removing dense vegetation reduces the risk of wildfires and keeps your property safer year-round.'),
      ('Boost Property Value', 'A clean, level property not only looks better — it’s more usable and appealing to potential buyers or renters.'),
      ('Support Healthy Land Management', 'Clearing dead or invasive vegetation gives native plants and grasses room to thrive.')]])
      + P('When you’re ready to make your land usable and attractive again, R&amp;M Dozer Service has the tools and experience to make it happen.', True), True)
  + SECTION(MEDIA_TEXT(H(2, 'Lot Clearing for Homes, Farms, and Businesses')
      + P('Whether you’re a homeowner needing space for a new build or a rancher reclaiming grazing land, we provide lot clearing services that fit your needs. We handle:')
      + UL(['Tree and stump removal', 'Debris hauling and disposal', 'Small-scale grading and leveling', 'Fence line clearing', 'Preparation for driveways, pads, or utilities'])
      + P('We’ll leave your property clean, level, and ready for your next step — no headaches, no delays.'),
      VIDEO(U + '2026/10/Video_1.mov')))
  + SECTION(H(2, 'Why Choose R&amp;M Dozer Service?', True) + GRID([CARD(t, P(x, True)) for t, x in [
      ('Locally Owned &amp; Operated', 'Based in Goliad, TX, we understand local soil conditions, vegetation types, and land use needs.'),
      ('Reliable Heavy Equipment', 'Our dozers, root plows, and excavators can take on tough terrain and thick brush with ease.'),
      ('Experienced Operators', 'We know how to get the job done right the first time — safely, efficiently, and to your specifications.'),
      ('Customized Solutions', 'Every project is unique. We tailor our clearing process to fit your land’s condition and your goals.'),
      ('Long-Lasting Results', 'From start to finish, our work is designed to provide durable, low-maintenance results that last for years.')]]), True)
  + SECTION(H(2, 'Get a Free Estimate Today', True)
      + P('When you’re ready to start your project, trust R&amp;M Dozer Service, LLC for professional land clearing and lot clearing services in Goliad, TX and nearby communities.', True)
      + P('We’ll help you open up your property, improve its usability, and set the foundation for your next project.', True) + CALL)
)

# ---------- land grading ----------
pages['land-grading'] = (
  HERO(S + '495623359_1173748517883592_219690753427370762_n-1.jpg', 'Land Grading Services in ' + Y('Goliad, TX'),
       'Start Your Project on Solid Ground with R&amp;M Dozer Service, LLC')
  + SECTION(MEDIA_TEXT(H(2, 'The First Step to a Strong Foundation')
      + P('Before any structure goes up, the land beneath it needs to be ready—and that starts with proper <strong>land grading</strong>. Whether you’re building a barn, shed, arena, or home, <strong>R&amp;M Dozer Service, LLC</strong> is here to make sure your site is level, compacted, and ready for construction.')
      + P('With over 40 years of combined experience, we’ve provided reliable <strong>ground leveling</strong> and <strong>site preparation</strong> for countless property owners throughout <strong>Goliad, TX</strong> and the surrounding South Texas area. We handle everything from small pad sites to large-scale grading projects with precision and care.'),
      IMG(S + '475971190_1102533138338464_5773615723337461320_n-1.jpg', 'Land grading project by R&M Dozer Service in Goliad, TX'), media_first=True))
  + SECTION(MEDIA_TEXT(H(2, 'Why Land Grading Matters')
      + P('<strong>Land grading</strong> isn’t just about making things flat—it’s about making them stable, safe, and ready for long-term use. Proper grading ensures your structure sits on solid, even ground and helps prevent problems down the line like:')
      + UL(['Foundation shifting or cracking', 'Water drainage issues or pooling', 'Erosion and soil instability', 'Delays in construction scheduling', 'Long-term maintenance headaches'])
      + P('When done right, grading sets the tone for the rest of the project—and we make sure it’s done right the first time.'),
      IMG(S + '476114484_1102532885005156_6240279040269092886_n.jpg', 'Land grading project by R&M Dozer Service in Goliad, TX – photo 2')), True)
  + SECTION(H(2, 'Our Grading Services Include:', True) + P('We offer complete <strong>land grading</strong> services for a variety of needs, including:', True) + GRID([
      CARD('Building Pad Grading', P('We’ll level and compact your site to create a stable base for structures like:', True) + UL(['Barns', 'Sheds', 'Metal buildings', 'Arenas', 'Cattle pens', 'Equipment storage'], None)),
      CARD('Slope Correction &amp; Drainage Control', P('Need to fix uneven terrain or redirect water runoff? We grade to promote proper drainage and reduce erosion risk—especially important here in South Texas.', True)),
      CARD('Lot Grading &amp; Land Smoothing', P('For property improvements, landscaping, or future construction. Great for new home builds or clearing uneven areas.', True)),
      CARD('Agricultural &amp; Ranch Grading', P('We also handle grading for ranch roads, livestock areas, and feedlots—built with functionality and heavy use in mind.', True))]))
  + SECTION(MEDIA_TEXT(H(2, 'Equipped for Every Job')
      + P('We use powerful bulldozers and specialized grading equipment to move dirt efficiently and shape the land to your specs. Whether it’s a small project or a few acres of prep, we’ve got the tools—and the experience—to do it right.')
      + P('As one of the leading <strong>land grading contractors</strong> in the region, we’re also fully licensed, insured, and ready to tackle tough terrain, rocky soil, and custom grading needs.'),
      IMG(S + '493951881_1169318761659901_5641962488969415188_n-1.jpg', 'Land grading project by R&M Dozer Service in Goliad, TX – photo 3')), True)
  + SECTION(H(2, 'Why Choose R&amp;M Dozer Service?', True)
      + P('There are plenty of <strong>land clearing companies</strong> out there, but few offer the full-service approach and experience we bring to every job. We’re a family-run business with deep roots in Goliad County, and we pride ourselves on honest work, local expertise, and long-term customer relationships.', True)
      + GRID([CARD(t) for t in ['40+ years of combined experience', 'Locally owned and operated', 'Precise grading with professional equipment', 'Free estimates and fair, up-front pricing', 'Fully insured for your peace of mind']]))
  + SECTION(H(2, 'Turn to us for professional land grading services in Goliad, TX and the surrounding areas', True)
      + H(3, 'Need a Flat Surface for Your New Building?', True)
      + P('One of the most important steps of any construction project is making sure the building pads are installed on a flat and compacted surface. There’s no better way to make sure your building pads are properly installed than with precise land grading services from R&amp;M Dozer Service, LLC.', True)
      + P('We’ll use our heavy-duty bulldozers and other grading equipment to clear your land and create the level surface you need to get your building project started.', True)
      + P('Give us a call to schedule land grading services in Goliad, TX or surrounding areas. We’ll be glad to give you a free estimate.', True), True)
  + SPLIT(H(2, 'Serving Goliad and Surrounding Communities')
      + P('We proudly offer <strong>land grading services</strong> in <strong>Goliad, TX</strong>, as well as <strong>Victoria, Refugio, Beeville</strong>, and the surrounding South Texas areas. If you’re looking for reliable, experienced pros to handle your <strong>site prep</strong>, <strong>lot clearing</strong>, or <strong>land grading</strong>, we’re ready to help.'),
      S + '493202979_1178033844121726_1549519807093211838_n-1.jpg', 'Grading equipment preparing a pad')
  + SECTION(H(2, 'We won’t let anything stand in the way of your construction project', True)
      + P('When you need the services of a <a href="/">ground leveling company near Goliad, TX</a>, look no further than R&amp;M Dozer Service. We’ll go above and beyond to prepare your land for the job ahead. We can create the space you need to build a…', True)
      + P('Shed · Arena · Cattle Pen · Barn · House', True)
      + H(3, 'Get your project started off on the right foot. Contact us today to get ground leveling services lined up.', True) + BTN('Contact Us', '/contact/', True))
  + SECTION(H(2, 'Let’s Get Your Project Moving', True)
      + P('No matter what you’re planning to build, it all starts with the land—and we’ll make sure yours is ready. Reach out to <strong>R&amp;M Dozer Service, LLC</strong> today for expert grading and <strong>site preparation</strong> services you can count on.', True)
      + P('<strong>Call now to schedule a free estimate and talk with a land grading contractor near you.</strong>', True) + CALL, True)
)

# ---------- brush clearing ----------
pages['brush-clearing'] = (
  HERO(S + '494376792_1169318838326560_2522217565677568221_n-1.jpg', 'Brush Clearing Services in ' + Y('Goliad, TX') + ' and Surrounding Areas')
  + SECTION(MEDIA_TEXT(H(2, 'Keep Your Property Looking Its Best')
      + P('Uncontrolled brush and overgrown vegetation don’t just make your land look messy—they can also create long-term problems for your property. At R&amp;M Dozer Service, LLC, we provide professional brush clearing services in Goliad, TX and the surrounding areas to help you maintain a healthy, attractive, and functional landscape.')
      + P('With the use of heavy-duty bulldozers and specialized equipment, we can quickly and efficiently clear away thick brush, shrubs, saplings, and unwanted trees. Whether you need a wide-open pasture, a cleared pathway, or simply want to improve the appearance of your land, our team is here to deliver results that last.'),
      IMG(S + '494689465_1169318688326575_5654520682383494968_n-1.jpg', 'Brush clearing project by R&M Dozer Service in Goliad, TX')))
  + SECTION(H(2, 'Benefits of Brush Clearing', True) + GRID([CARD(t, P(x, True)) for t, x in [
      ('Improved Land Appearance', 'A cleared property looks well-kept and welcoming.'),
      ('Healthier Growth for Grass &amp; Wildlife', 'Removing unwanted brush allows grass to grow stronger and provides better forage for cattle and deer.'),
      ('Protect Larger Trees', 'Eliminating competition from invasive plants helps your more valuable trees thrive.'),
      ('Fire Prevention &amp; Safety', 'Dense brush can act as fuel for wildfires. Clearing reduces risk and keeps your property safer.'),
      ('Increase Usable Space', 'Make room for barns, new fencing, pastures, trails, or recreational areas.')]])
      + P('Show your property and your plants some TLC. <a href="/contact/">Reach out today</a> to schedule brush clearing services in Goliad, TX or nearby communities.', True), True)
  + SECTION(MEDIA_TEXT(H(2, 'Stop Brush From Growing Back with Root Plowing')
      + P('Clearing brush above the ground is only half the battle. If the roots remain, vegetation can quickly regrow, undoing your hard work. That’s why R&amp;M Dozer Service also provides root plowing services. By eliminating brush directly at the source, we ensure long-term results.')
      + P('Root plowing is especially useful if you’re:')
      + UL(['Preparing land for cattle to graze', 'Building a barn, shed, or other structure', 'Reclaiming overgrown pastures', 'Creating food plots or wildlife management areas', 'Reducing invasive plants that choke out native grasses'])
      + P('With our expertise and heavy machinery, you won’t have to worry about unwanted vegetation making a comeback. We’ll create a clear, manageable property that’s ready for your goals.'),
      IMG(S + '493030797_1169318661659911_2380844639643624123_n.jpg', 'Brush clearing project by R&M Dozer Service in Goliad, TX – photo 2')))
  + SECTION(H(2, 'Why Choose R&amp;M Dozer Service?', True) + GRID([CARD(t, P(x, True)) for t, x in [
      ('Local Expertise', 'Proudly serving Goliad, TX and surrounding areas with a deep understanding of local land and vegetation.'),
      ('Heavy-Duty Equipment', 'We use bulldozers and root plows designed to handle tough brush and thick growth.'),
      ('Efficient &amp; Reliable Service', 'Fast turnaround without sacrificing quality.'),
      ('Landowner-Focused Solutions', 'Whether it’s ranching, farming, hunting, or home improvement, we tailor our clearing services to your needs.'),
      ('Long-Term Results', 'Our root plowing prevents regrowth, saving you time and money down the road.')]]), True)
  + SPLIT(H(2, 'We’ll keep your brush from growing back')
      + P('If you’re looking to build a barn or create an open space where cattle can graze, rely on R&amp;M Dozer Service for root plowing services in Goliad, TX and the surrounding areas. We can eliminate your brush directly at the source so you won’t have to worry about unwanted vegetation making a comeback on your property.'),
      S + '480499050_1112277377364040_4949758580130374384_n-1.jpg', 'Cleared pasture after brush clearing')
  + SECTION(H(2, 'Get Started Today', True)
      + P('When it comes to maintaining your land, don’t let brush and overgrowth take control. Trust R&amp;M Dozer Service, LLC for dependable brush clearing and root plowing services in Goliad, TX and the surrounding areas.', True)
      + P('Call us today to request a free estimate and see how we can transform your property.', True) + CALL
      + H(3, 'Give us a call to schedule root plowing services. We offer free estimates.', True) + BTN('Contact Us', '/contact/', True))
)

# ---------- fence line clearing ----------
pages['fence-line-clearing'] = (
  HERO(S + '494973674_1169318754993235_8912477651340720091_n-1.jpg', 'Fence Line Clearing Services Near ' + Y('Goliad, TX'))
  + SECTION(MEDIA_TEXT(H(2, 'Keep Your Fence Out of Harm’s Way')
      + P('Your fence is only as strong as the ground and space around it. When tree branches, brush, and roots start creeping in, they can damage posts, weaken support, and shorten the lifespan of your fence. That’s where R&amp;M Dozer Service, LLC comes in.')
      + P('We provide professional fence line clearing services in Goliad, TX and surrounding areas, using heavy-duty equipment to clear away vegetation that threatens the integrity of your fence. By keeping your fence line open and maintained, you’ll ensure your fencing system lasts longer and performs better.'),
      IMG(S + 'FenceLineClearing2-1920w.webp', 'Fence line clearing project by R&M Dozer Service in Goliad, TX')))
  + SECTION(H(2, 'Why Fence Line Clearing Matters', True)
      + P('A properly maintained fence line isn’t just about looks—it’s about protection and longevity. Clearing out unwanted vegetation provides:', True)
      + UL(['<strong>Stronger Fence Support</strong> – Roots and brush won’t push against your posts or wiring.', '<strong>Easier Fence Maintenance</strong> – Open access makes repairs, inspections, and upgrades simple.',
            '<strong>Improved Property Appearance</strong> – Clean fence lines give your land a well-kept, professional look.', '<strong>Longer Fence Lifespan</strong> – Protect your investment by preventing damage from overgrowth.',
            '<strong>Better Land Use</strong> – Cleared lines make it easier for cattle, wildlife, or equipment to move freely.'])
      + P('If you’re serious about protecting your property lines, keeping vegetation under control is essential.', True)
      + P('Contact R&amp;M Dozer Service today to schedule fence line clearing services in Goliad, TX and get a free estimate.', True), True)
  + SECTION(MEDIA_TEXT(H(2, 'Fence Removal Services in Goliad, TX')
      + P('Sometimes clearing the fence line isn’t enough—if your fence is old, damaged, or broken down, it may be time for a replacement. That’s where our team steps in.')
      + P('At R&amp;M Dozer Service, LLC, we also provide fast and efficient fence removal services. Whether you’ve got a few hundred feet of fencing or miles of it, we have the equipment and experience to haul it away quickly.')
      + H(3, 'Benefits of Professional Fence Removal:')
      + UL(['<strong>Save Time &amp; Energy</strong> – Don’t waste days pulling posts and wire by hand—we handle the heavy lifting.', '<strong>All Fencing Types</strong> – We can remove barbed wire, wooden posts, cattle panels, chain link, or other fencing.',
            '<strong>Land Ready for New Installation</strong> – With your old fence out of the way, you can get your new one up without delays.', '<strong>Safe &amp; Efficient</strong> – Our team works carefully to remove fencing without leaving behind dangerous debris.'])
      + P('When you hire R&amp;M Dozer Service, you can trust that your fence removal will be handled quickly and completely, so you can move forward with your property improvements.'),
      IMG(S + 'IMG_6426.jpg', 'Fence line clearing project by R&M Dozer Service in Goliad, TX – photo 2'), media_first=True))
  + SECTION(H(2, 'Why Choose R&amp;M Dozer Service?', True) + GRID([CARD(t) for t in ['Locally owned and operated in Goliad, TX', 'Heavy equipment for efficient clearing and removal', 'Experienced in land management and rural property care', 'Reliable, prompt, and professional service', 'Free estimates with no hassle']]), True)
  + SECTION(H(2, 'Schedule Your Service Today', True)
      + P('Don’t let overgrowth damage your fence—or let an old fence hold back your plans. Trust R&amp;M Dozer Service, LLC for reliable fence line clearing and fence removal services in Goliad, TX and the surrounding areas.', True)
      + P('Call now to request your free estimate and keep your property lines protected.', True) + CALL
      + H(3, 'Reach out to schedule fast and easy fence removal services near Goliad, TX.', True) + BTN('Contact Us', '/contact/', True))
)

# ---------- pond & lakes ----------
pages['pond-lakes'] = (
  HERO(S + '473812358_1089397292985382_7010460640351470307_n-1.jpg', 'Pond &amp; Lake Construction in ' + Y('Goliad, TX'),
       'R&amp;M Dozer Service, LLC – Building Texas Ponds for Over 40 Years')
  + SECTION(MEDIA_TEXT(H(2, 'Build Something Beautiful and Functional on Your Land')
      + P('Whether you’re looking to add a peaceful, scenic pond to your property or you need a larger lake for livestock and water retention, R&amp;M Dozer Service, LLC is the team to call. With over four decades of combined experience, we specialize in pond installation and lake construction throughout Goliad, TX, and the surrounding South Texas region.')
      + P('We don’t just dig a hole and fill it with water—we create water features that last. Every pond or lake we build is custom-designed for the land it’s on and the purpose it serves.'),
      IMG(S + 'R-M-Dozer-Service-LLC-pond-1920w.jpg', 'Pond construction project by R&M Dozer Service in Goliad, TX')))
  + SECTION(H(2, 'Why Add a Pond or Lake to Your Property?', True)
      + P('A well-designed pond can offer both practical and personal benefits. Here’s why so many property owners trust us to bring their water feature dreams to life:', True)
      + GRID([CARD(t, P(x, True)) for t, x in [
          ('Water Source for Livestock', 'Stock ponds provide a steady water supply for cattle, horses, and other livestock—saving time, money, and effort over the long run.'),
          ('Wildlife Attraction', 'Ponds and lakes naturally attract deer, birds, and other native wildlife. They’re a great addition to hunting properties or conservation-focused land.'),
          ('Recreation &amp; Enjoyment', 'From fishing and swimming to kayaking and nature watching, ponds offer something for the whole family to enjoy.'),
          ('Aesthetic Value', 'Let’s be honest—a beautiful pond just makes your land feel complete. It adds visual interest, serenity, and long-term value.'),
          ('Water Management', 'Properly built ponds can help with stormwater control, erosion prevention, and long-term water conservation.')]]), True)
  + SECTION(H(2, 'Custom Pond Installation – Built Around Your Land', True)
      + P('No two properties are alike, and that’s why we never take a one-size-fits-all approach. Our pond installation process is based on a careful understanding of your land’s layout, drainage patterns, and soil quality.', True)
      + H(3, 'Here’s what you can expect:', True) + GRID([CARD(t, P(x, True)) for t, x in [
          ('Initial Consultation', 'We meet with you on-site to walk the property, discuss your goals, and assess the area.'),
          ('Design &amp; Planning', 'We consider water sources, depth requirements, size, location, runoff, and more.'),
          ('Clearing &amp; Excavation', 'Using heavy-duty dozers and excavation equipment, we clear the area and begin digging to spec.'),
          ('Shaping &amp; Grading', 'We shape the pond bottom and shoreline for ideal depth, flow, and appearance. Proper land grading ensures water holds correctly and minimizes erosion.'),
          ('Compaction &amp; Sealing', 'We compact the soil properly and advise on sealing methods (natural clay, bentonite, or liners, depending on the site).'),
          ('Final Touches', 'We can also help with overflow control, spillways, access paths, and more—based on your intended use.')]]))
  + SPLIT(H(2, 'Need Something Bigger? Ask About Lake Construction')
      + P('Looking to go beyond a backyard pond? We also handle custom lake construction for ranches, recreational properties, and large-acreage parcels. These projects are larger in scope but follow the same principles: thoughtful design, proper prep, and quality execution.')
      + P('From small fishing lakes to larger reservoirs, we’ll help you design a water feature that fits your land—and your long-term goals.'),
      S + '493282647_1169318788326565_783104918054351765_n-1.jpg', 'Lake construction on a rural property')
  + SECTION(H(2, 'Why Choose R&amp;M Dozer Service, LLC?', True)
      + P('We’ve built our name on quality work, honest pricing, and local knowledge. We understand South Texas terrain better than most—and that’s crucial when it comes to water management.', True)
      + GRID([CARD(t) for t in ['40+ years of combined experience', 'Full-service excavation &amp; dozer work', 'Deep understanding of soil, grading, and water flow', 'Locally owned and operated in Goliad, TX', 'Friendly, no-pressure consultations', 'Always free estimates']])
      + P('We’re proud to be one of the go-to pond builders and lake construction contractors in the region. Whether you’re in Goliad, Victoria, Refugio, Beeville, or anywhere nearby—we’d be honored to help with your project.', True)
      + H(3, 'Call us now to arrange for lake construction services.', True) + BTN('Contact Us', '/contact/', True))
)

# ---------- gallery ----------
def gallery_block():
    h = (ORIG / 'html/gallery.html').read_text()
    photos = list(dict.fromkeys(re.findall(r'href="https://www\.randmdozer\.com/wp-content/uploads/(2025/09/[^"?]+\.(?:jpe?g|png|webp))"', h)))
    vids = list(dict.fromkeys(re.findall(r'uploads/(2025/09/[^"\'\\?]+\.mp4)', h.replace('\\/', '/'))))
    for f in photos + vids: assert (ORIG / 'media' / f).is_file(), f
    imgs = ''.join(block('image', f'<figure class="wp-block-image"><img src="{U + f}" alt="R&amp;M Dozer Service project photo {i}"/></figure>',
                         {'lightbox': {'enabled': True}, 'linkDestination': 'none'}) for i, f in enumerate(photos, 1))
    g = block('gallery', f'<figure class="wp-block-gallery alignwide has-nested-images columns-4 is-cropped rmd-gallery">{imgs}</figure>',
              {'columns': 4, 'linkTo': 'none', 'align': 'wide', 'className': 'rmd-gallery'})
    v = GROUP(''.join(VIDEO(U + f) for f in vids), 'rmd-videos', {'type': 'grid', 'minimumColumnWidth': '14rem'})
    print('gallery photos', len(photos), 'videos', len(vids))
    return SECTION(H(2, 'Image Gallery', True) + g) + SECTION(H(2, 'Video Gallery', True) + v, True)

pages['gallery'] = (
  HERO(S + 'IMG_4991.jpg', 'Gallery') + gallery_block()
  + SECTION(H(3, 'Reach out to schedule fast and easy Dozer services in Goliad &amp; Victoria, TX.', True) + BTN('Contact Us', '/contact/', True))
)

# ---------- contact ----------
MAP = block('html', '<div class="rmd-map"><iframe title="Map to R and M Dozer Service" loading="lazy" src="https://maps.google.com/maps?q=R%20and%20M%20Dozer%20Service&amp;t=m&amp;z=10&amp;output=embed&amp;iwloc=near"></iframe></div>')
pages['contact'] = (
  HERO(S + '493951881_1169318761659901_5641962488969415188_n-1.jpg', 'Contact R&amp;M for Bulldozer Service in ' + Y('Goliad TX'))
  + SECTION(COLS(
      (H(3, 'Contact Us') + block('shortcode', '[rmd_contact_form]'), None),
      (H(2, 'Looking for Bulldozer Services in Goliad, TX &amp; the surrounding areas?')
       + P('<strong>Rely on R&amp;M Dozer Service to help with your land clearing project</strong>')
       + P('Thank you for visiting the website of R&amp;M Dozer Service, LLC. We provide professional bulldozer services near Goliad, TX. Whether you want to install a pond, remove an old fence or clear out overgrown brush, we’ve got the heavy-duty equipment needed to get the job done.')
       + P(f'Call <a href="{PHONE}">(361) 212-7252</a> today to get started.'), None)))
  + SPLIT(H(3, 'R&amp;M Dozer Service, LLC')
      + P('<a href="https://maps.app.goo.gl/59rsFKfPeLhiG6Wq9">Goliad, TX 77963</a><br><a href="mailto:colton.rains@yahoo.com">colton.rains@yahoo.com</a><br>' + f'<a href="{PHONE}">(361) 212-7252</a>')
      + P('<strong>HOURS</strong><br>Mon - Sun: 24/7'),
      S + 'R-M-Dozer-Service-LLCContactus-2880w.jpg', 'Graded ground on a job site')
  + MAP
)

# ---------- thank you ----------
pages['thank-you'] = SECTION(
  H(1, 'Thank You for Reaching Out!', True)
  + P('<strong>Your message has been received.</strong>', True)
  + P('We appreciate your interest in R&amp;M Dozer Service, LLC.', True)
  + P('A member of our team will contact you soon to discuss your project and answer any questions you may have.', True)
  + P(f'If you need immediate assistance, please call us at <a href="{PHONE}">(361) 212-7252</a>.', True)
  + P('We look forward to helping you with your land clearing and grading needs in Goliad, TX and the surrounding areas.', True)
  + BTN('Return to Homepage', '/', True))
