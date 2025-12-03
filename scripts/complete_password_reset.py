import re
import urllib.request
import urllib.parse
import http.cookiejar

# URL tomada del email impreso en consola durante el test anterior
# El enlace impreso no incluía puerto; el servidor de desarrollo corre en :8000 por defecto.
RESET_URL = 'http://127.0.0.1:8000/reset/Mg/czzroo-fc79f1fbdc35694cad7a33bf192c731e/'
NEW_PASSWORD = 'NewBodega123!'

cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))

print('GET reset page...')
try:
    resp = opener.open(RESET_URL)
    html = resp.read().decode('utf-8')
except urllib.error.HTTPError as e:
    body = e.read().decode('utf-8', errors='replace')
    print('HTTPError during GET:', e.code, e.reason)
    print('Saving full response body to scripts/reset_error.html for inspection...')
    with open('scripts/reset_error.html', 'w', encoding='utf-8') as f:
        f.write(body)
    print('Saved. Showing first 3000 chars:')
    print(body[:3000])
    raise

# extraer csrf token
m = re.search(r"name=['\"]csrfmiddlewaretoken['\"] value=['\"]([0-9a-fA-F]+)['\"]", html)
if not m:
    # try a more permissive regex
    m = re.search(r"""name=["']csrfmiddlewaretoken["']\s+value=["']([^"']+)["']""", html)

if not m:
    print('No se encontró csrfmiddlewaretoken en la página. Mostrando un fragmento de la página para diagnóstico:')
    print(html[:1000])
    raise SystemExit(1)

csrf = m.group(1)
print('CSRF token found:', csrf)

post_data = {
    'csrfmiddlewaretoken': csrf,
    'new_password1': NEW_PASSWORD,
    'new_password2': NEW_PASSWORD,
}

encoded = urllib.parse.urlencode(post_data).encode('utf-8')

headers = {
    'Referer': RESET_URL,
    'Content-Type': 'application/x-www-form-urlencoded',
}

print('POST new password...')
req = urllib.request.Request(RESET_URL, data=encoded, headers=headers)
res = opener.open(req)
body = res.read().decode('utf-8')
print('POST resulted in HTTP status:', res.getcode())

# Heurística: buscar texto de confirmación o redirección final
if 'Tu contraseña se ha restablecido correctamente' in body or 'has establecido tu nueva contraseña' in body or res.geturl().endswith('/reset/complete/'):
    print('La página indicó que el restablecimiento fue exitoso o redirigió a complete.')
else:
    print('No detecté confirmación textual. URL final:', res.geturl())
    # imprimimos parte del cuerpo para diagnosticar
    print(body[:800])

print('Terminado')
