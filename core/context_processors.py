def site_context(request):
    services = [
        {
            'slug': 'ganchi-junior',
            'name': 'Ganchi Junior',
            'tag': 'Mystery Package',
            'short': 'A fictional kidnapping-themed comedy package with character drama, chaos, and a perfectly absurd “booking” experience.',
            'icon': '🕶️',
            'accent': '#c43a2f',
        },
        {
            'slug': 'chandralekha',
            'name': 'Chandralekha',
            'tag': 'Letter Writing Service',
            'short': 'Love letters, apology notes, friendship messages — all written in dangerously simple English with maximum emotion.',
            'icon': '💌',
            'accent': '#d4a45a',
        },
        {
            'slug': 'tipu-pana',
            'name': 'Tipu Pana',
            'tag': 'Lost & Found / Mystery',
            'short': 'A fictional mystery desk for missing items, suspicious stories, and “how did this even happen?” entertainment.',
            'icon': '🔎',
            'accent': '#8fa06a',
        },
        {
            'slug': 'atmaram',
            'name': 'Atmaram',
            'tag': 'Crime Fiction Package',
            'short': 'Dark comedy crime tales, interactive storytelling, and character-led scenarios from the other side.',
            'icon': '🕯️',
            'accent': '#9b6a6a',
        },
        {
            'slug': 'officer-arjun-verma',
            'name': 'Officer Arjun Verma',
            'tag': 'Justice Package',
            'short': 'A fictional justice desk where messy stories meet accountability, awareness, and a wink of drama.',
            'icon': '⚖️',
            'accent': '#7aa0b8',
        },
    ]
    return {
        'site_name': 'Gunda Gardi',
        'nav_services': services,
    }
