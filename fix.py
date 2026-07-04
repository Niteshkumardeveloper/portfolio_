with open('script.js', 'r') as f:
    content = f.read()

content = content.replace(
    'createParticles();startEyebrowTyping();startHeroHeadlineTyping();',
    'createParticles();\nstartEyebrowTyping();\nstartHeroHeadlineTyping();'
)

with open('script.js', 'w') as f:
    f.write(content)

print('Fixed!')
