from django.shortcuts import render
from django.http import Http404

SERVICES = [
    {
        'slug': 'ganchi-junior',
        'name': 'Ganchi Junior',
        'tag': 'Mystery Package',
        'tagline': 'Big drama. Small details. Totally fictional.',
        'short': 'A fictional kidnapping-themed comedy package with character drama, chaos, and a perfectly absurd “booking” experience.',
        'icon': '🕶️',
        'accent': '#c43a2f',
        'character': 'Ganchi Junior',
        'features': ['Character-driven mystery setup', 'Fictional booking demo', 'Comedy-first storytelling', 'Dramatic confirmation moment'],
        'how': ['Pick the package', 'Set the (fictional) scene', 'Watch the chaos unfold', 'Get a hilarious case receipt'],
        'faq': [('Is this real?', 'No. It is a fictional comedy experience inspired by the show’s world.'), ('Who is it for?', 'Fans who enjoy the characters, dark humour, and over-the-top gangster drama.')],
    },
    {
        'slug': 'chandralekha',
        'name': 'Chandralekha',
        'tag': 'Letter Writing Service',
        'tagline': 'Feelings delivered. Grammar optional.',
        'short': 'Love letters, apology notes, friendship messages — all written in dangerously simple English with maximum emotion.',
        'icon': '💌',
        'accent': '#d4a45a',
        'character': 'Chandralekha',
        'features': ['Love / friendship / apology letters', 'Simple English, strong feelings', 'Custom fictional requests', 'Shareable dramatic drafts'],
        'how': ['Choose your letter type', 'Tell us the mood', 'Receive a heartfelt masterpiece', 'Send it (at your own risk)'],
        'faq': [('Can I request a custom letter?', 'Yes — in this fictional demo, you can pick the vibe and we craft the words.'), ('Is it serious?', 'Serious emotions. Comedy delivery.')],
    },
    {
        'slug': 'tipu-pana',
        'name': 'Tipu Pana',
        'tag': 'Lost & Found / Mystery',
        'tagline': 'If it’s missing, there’s a story.',
        'short': 'A fictional mystery desk for missing items, suspicious stories, and “how did this even happen?” entertainment.',
        'icon': '🔎',
        'accent': '#8fa06a',
        'character': 'Tipu Pana',
        'features': ['Fictional item catalogue', 'Mystery story cards', 'Entertainment challenges', 'Character-led interactions'],
        'how': ['Report a “missing” item', 'Open the mystery file', 'Follow the clues', 'Recover the story (item not guaranteed)'],
        'faq': [('Do you actually find things?', 'We find laughs. The items are part of a fictional experience.'), ('What kind of items?', 'Anything from keys to dignity — all in good humour.')],
    },
    {
        'slug': 'atmaram',
        'name': 'Atmaram',
        'tag': 'Crime Fiction Package',
        'tagline': 'Stories from the dark side (with a punchline).',
        'short': 'Dark comedy crime tales, interactive storytelling, and character-led scenarios from the other side.',
        'icon': '🕯️',
        'accent': '#9b6a6a',
        'character': 'Atmaram',
        'features': ['Interactive fiction scenarios', 'Dark-comedy storytelling', 'Character-based mysteries', 'Episode-style reveals'],
        'how': ['Enter the story', 'Choose your path', 'Meet the unexpected', 'Unlock the ending'],
        'faq': [('Is it scary?', 'More spooky-funny than scary — it’s a comedy thriller vibe.'), ('Is this based on real crime?', 'No. All scenarios are fictional entertainment.')],
    },
    {
        'slug': 'officer-arjun-verma',
        'name': 'Officer Arjun Verma',
        'tag': 'Justice Package',
        'tagline': 'Every story deserves an ending.',
        'short': 'A fictional justice desk where messy stories meet accountability, awareness, and a wink of drama.',
        'icon': '⚖️',
        'accent': '#7aa0b8',
        'character': 'Officer Arjun Verma',
        'features': ['Fictional case files', 'Awareness & accountability stories', 'Investigation-themed content', 'Justice-led conclusions'],
        'how': ['Open a case file', 'Review the clues', 'Follow the investigation', 'See justice served (fictionally)'],
        'faq': [('Can I report real crimes here?', 'No. This is a fictional promo site. For real emergencies, contact your local authorities.'), ('What’s the point?', 'To close the loop on the stories with a justice-and-awareness angle.')],
    },
]


def _get_service(slug):
    for s in SERVICES:
        if s['slug'] == slug:
            return s
    return None


def home(request):
    return render(request, 'core/home.html', {
        'services': SERVICES,
        'page_title': 'Home',
    })


def about(request):
    team = [
        {'name': 'The Boss', 'role': 'Founder & Visionary', 'note': 'Had money, power, and boredom. Found a business model.'},
        {'name': 'The Crew', 'role': 'Operations', 'note': 'Handling “customer experience” with questionable professionalism.'},
        {'name': 'The Wildcards', 'role': 'Special Packages', 'note': 'Every service comes with a personality. Sometimes too much of it.'},
    ]
    return render(request, 'core/about.html', {'team': team, 'page_title': 'About Us'})


def services(request):
    return render(request, 'core/services.html', {'services': SERVICES, 'page_title': 'Services'})


def service_detail(request, slug):
    service = _get_service(slug)
    if not service:
        raise Http404('Service not found')
    others = [s for s in SERVICES if s['slug'] != slug][:3]
    return render(request, 'core/service_detail.html', {
        'service': service,
        'others': others,
        'page_title': service['name'],
    })


def how_it_works(request):
    steps = [
        {'num': '01', 'title': 'Visit the Site', 'text': 'Step into the world of Gunda Gardi — where the interface is slick and the ideas are… bold.'},
        {'num': '02', 'title': 'Pick a Package', 'text': 'Browse five wildly different “services,” each run by a character with their own style.'},
        {'num': '03', 'title': 'Read the File', 'text': 'Open the details, meet the character, and see how the fictional service works.'},
        {'num': '04', 'title': 'Try the Demo', 'text': 'Play through a fictional interaction or story moment built for laughs.'},
        {'num': '05', 'title': 'Get a Confirmation', 'text': 'Receive a humorous confirmation screen. No real gangsters were booked in this process.'},
    ]
    return render(request, 'core/how_it_works.html', {'steps': steps, 'page_title': 'How It Works'})


def p_map(request):
    markers = [
        {'name': 'Shady Chowk Outpost', 'type': 'Police Station (Fictional)', 'status': 'On chai break', 'x': 28, 'y': 35},
        {'name': 'Gulaab Nagar', 'type': 'Case Marker', 'status': 'Missing mithai box', 'x': 62, 'y': 28},
        {'name': 'Old Mill Junction', 'type': 'Case Marker', 'status': 'Suspicious love letter', 'x': 48, 'y': 58},
        {'name': 'Cinema Galli', 'type': 'Hotspot (Story)', 'status': 'Dramatic monologue reported', 'x': 75, 'y': 62},
        {'name': 'Sector 7 Thana', 'type': 'Police Station (Fictional)', 'status': 'Files “processing”', 'x': 18, 'y': 68},
    ]
    return render(request, 'core/p_map.html', {'markers': markers, 'page_title': 'P-Map'})


def entertainment(request):
    videos = [
        {'title': 'Gangster Diaries: Episode 1', 'category': 'Gangster Diaries', 'duration': '02:14', 'desc': 'A day in the life of a very serious businessman.'},
        {'title': 'Street Stories: The Deal', 'category': 'Street Stories', 'duration': '01:48', 'desc': 'Negotiations, but make them dramatic.'},
        {'title': 'Comedy Moments: Wrong Address', 'category': 'Comedy Moments', 'duration': '00:59', 'desc': 'When the plan meets reality.'},
        {'title': 'Behind the Scenes', 'category': 'Behind the Scenes', 'duration': '03:20', 'desc': 'The madness behind the madness.'},
        {'title': 'Original Episodes Teaser', 'category': 'Original Episodes', 'duration': '01:10', 'desc': 'A taste of the world of Guns & Gulaabs.'},
        {'title': 'Character Intro: The Crew', 'category': 'Gangster Diaries', 'duration': '01:35', 'desc': 'Meet the people you probably shouldn’t hire.'},
    ]
    return render(request, 'core/entertainment.html', {'videos': videos, 'page_title': 'Entertainment'})


def crime_justice(request):
    cases = [
        {'id': 'GG-014', 'title': 'The Case of the Vanishing Scooter', 'status': 'Resolved (fictionally)', 'level': 'Mild Chaos'},
        {'id': 'GG-021', 'title': 'The Love Letter Mix-Up', 'status': 'Under Review', 'level': 'Emotional Damage'},
        {'id': 'GG-033', 'title': 'Midnight Mithai Mystery', 'status': 'Open', 'level': 'Sticky Situation'},
        {'id': 'GG-047', 'title': 'The Dramatic Disappearance', 'status': 'Story Filed', 'level': 'Maximum Drama'},
    ]
    return render(request, 'core/crime_justice.html', {'cases': cases, 'page_title': 'Crime & Justice'})


def contact(request):
    sent = False
    if request.method == 'POST':
        sent = True
    return render(request, 'core/contact.html', {'sent': sent, 'page_title': 'Contact'})
