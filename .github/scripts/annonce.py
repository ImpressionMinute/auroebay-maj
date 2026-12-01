"""Construit l'annonce Discord à partir de version.json et l'envoie au webhook."""
import json, os, sys, urllib.request

hook = os.environ.get("DISCORD_WEBHOOK", "").strip()
if not hook.startswith("https://discord.com/api/webhooks/"):
    sys.exit("Secret DISCORD_WEBHOOK absent ou invalide.")

v = json.load(open("version.json", encoding="utf-8"))
version = v["version"]
# The ↻ reminder and the Store line have their own blocks below.
keep = [n for n in v.get("notes", []) if not n.startswith("⚠️") and "Chrome Web Store" not in n]
notes = "\n".join(f"• {n}" for n in keep[:8]) or "Corrections et améliorations."
store = "https://chromewebstore.google.com/detail/hnneehonfiaonbcgkbobhfadamgcmfcl"
guide = "https://auroebay.netlify.app/mise-a-jour.html"
raw = "https://raw.githubusercontent.com/ImpressionMinute/auroebay-maj/main"
mac = f"curl -fsSL {raw}/maj-mac.sh | bash"

fix = os.environ.get("CORRECTION", "").lower() == "true"

payload = {
    "username": "AurOEBay",
    "avatar_url": f"{raw}/icone.png",
    "content": f"✏️ Annonce corrigée : **AurOEBay {version}**" if fix else f"@everyone 🚀 **AurOEBay {version}** est disponible !",
    "allowed_mentions": {"parse": [] if fix else ["everyone"]},
    "embeds": [{
        "title": f"🚀 AurOEBay {version}",
        "color": 0xFF6A2B,
        "description": f"**Nouveautés**\n{notes}"[:4000],
        "fields": [
            {"name": "✅ Tu as AurOEBay du Chrome Web Store ?", "value": "Rien à faire : la mise à jour arrive toute seule."},
            {"name": "🚀 Tu as encore la version dossier ?", "value": f"Fais cette mise à jour une dernière fois, puis passe au Chrome Web Store : ⚙️ Paramètres → « Passer à AurOEBay du Chrome Web Store » (2 minutes, tes produits, ventes et réglages suivent). Ensuite, plus jamais de commande.\n[La fiche AurOEBay sur le Chrome Web Store]({store})"},
            {"name": "🍎 Mac (version dossier) : ouvre Terminal, colle puis Entrée", "value": f"```\n{mac}\n```"},
            {"name": "🪟 Windows (version dossier)", "value": f"Pas de commande (Windows la bloque) : télécharge et remplace le dossier en 4 étapes, tout est expliqué ici 👉 [mise à jour Windows]({guide})"},
            {"name": "👉 Dernière étape (version dossier)", "value": "Ouvre chrome://extensions, clique la flèche ronde ↻ sur la carte AurOEBay, puis recharge tes onglets eBay et AliExpress. Tes données sont gardées.\nUn souci ? Pose ta question dans #questions 💬"},
        ],
        "footer": {"text": "AurOEBay · le copilote du dropshipping eBay"},
    }],
}
req = urllib.request.Request(hook, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json", "User-Agent": "AurOEBay-annonce"})
with urllib.request.urlopen(req, timeout=20) as r:
    print("Annonce envoyée", r.status)
