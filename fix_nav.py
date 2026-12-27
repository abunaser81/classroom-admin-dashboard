import os, re

# Single Login button in home navigation (sign-up is linked from the login page)
path = 'components/HomePage.js'
text = open(path, encoding='utf-8').read()
text = re.sub(r'\s*<Link href="/signup">Sign up</Link>', '', text)
text = re.sub(r'\s*<Link href="/dashboard" className="home-nav-cta">Open dashboard</Link>', '', text)
text = text.replace('<Link href="/login">Log in</Link>', '<Link href="/login" className="home-nav-cta">Login</Link>')
open(path, 'w', encoding='utf-8').write(text)

# Correct GitHub language detection: this is a JavaScript/CSS/SQL project, not Python
attributes = '''# GitHub Linguist: classify this Next.js project correctly
*.js linguist-language=JavaScript
*.mjs linguist-language=JavaScript
*.jsx linguist-language=JavaScript
*.css linguist-language=CSS
*.sql linguist-language=SQL
*.html linguist-language=HTML
*.json linguist-language=JSON
*.toml linguist-language=TOML
*.yaml linguist-language=YAML
*.yml linguist-language=YAML
*.md linguist-documentation
package-lock.json linguist-generated=true
*.py linguist-vendored=true linguist-generated=true
'''
open('.gitattributes', 'w', encoding='utf-8').write(attributes)

# Remove any Python files other than this temporary script (workflow deletes this one)
for root, dirs, files in os.walk('.'):
    if '.git' in root or 'node_modules' in root:
        continue
    for name in files:
        if name.endswith('.py') and name != 'fix_nav.py':
            os.remove(os.path.join(root, name))
            print('Removed', os.path.join(root, name))
print('Navigation and language fix complete')
