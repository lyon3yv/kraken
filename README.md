# KRAKEN

Toolkit ofensivo todo-en-uno con interfaz de terminal para Kali Linux, adaptado a España: plantillas de marcas españolas, formato +34, hora de Madrid y proveedores SMS con cobertura en operadores españoles.

> KRAKEN orquesta binarios que ya existen (`nmap`, `hashcat`, `aircrack-ng`, `cloudflared`). No reinventa la rueda: la unifica en una sola consola.

## Módulos

| # | Módulo | Qué hace | Depende de |
|---|--------|----------|------------|
| 1 | Phishing | Landing clonada + túnel TLS + captura | `cloudflared` |
| 2 | Cam Phish | Cámara + geolocalización | `cloudflared` |
| 3 | SMS Bomber | Flood SMS +34 multiproveedor | API keys |
| 4 | Recon | whois, DNS, cabeceras, geoIP | `whois`, `dig` |
| 5 | Portscan | Nmap top-puertos | `nmap` |
| 6 | Hashcrack | Identificación + diccionario | `hashcat` |
| 7 | Payloads | Reverse shells + listener | `nc` |
| 8 | WiFi | Monitor mode + handshake | `aircrack-ng` |

Plantillas: `correos`, `caixabank`, `amazon-es`, `netflix-es`, `dgt`. Todas redirigen al sitio oficial tras la captura.

## Instalación

```bash
chmod +x install.sh
sudo ./install.sh
kraken
