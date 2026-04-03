# 🛡️ Micro-IDS: Operación Vigilante con Scapy

## 📖 Descripción del Proyecto
Este proyecto es un Sistema de Detección de Intrusiones (IDS) ligero desarrollado en Python. A diferencia de los métodos pasivos, este sensor realiza un análisis de paquetes en tiempo real a nivel de capa de red (L3) y transporte (L4) para identificar patrones de escaneo maliciosos.


## 🚀 Capacidades Implementadas
- **Análisis de Flags TCP:** Filtrado específico de paquetes SYN para detectar intentos de inicio de conexión, diferenciándolos del tráfico establecido o ICMP (Pings).
- **Detección Basada en Umbrales (Thresholding):** Identifica inundaciones de conexiones (Scanning) cuando una IP supera las 10 peticiones en una ventana de 10 segundos.
- **Correlación Temporal:** Implementa una ventana deslizante de tiempo para el reseteo de contadores, evitando falsos positivos por acumulación histórica.
- **Análisis de Comportamiento:** Capaz de distinguir entre tráfico legítimo y herramientas de auditoría como Nmap.

## 🔍 Hallazgos del Laboratorio (Post-Mortem)
Durante las pruebas de estrés entre Ubuntu y Metasploitable, identifiqué las siguientes limitaciones técnicas (que son la base para futuras mejoras):

|       Escenario        |   Resultado  |                                  Observación Técnica                                        | 
|------------------------|--------------|---------------------------------------------------------------------------------------------|               
| `Nmap -sT `(Connect)   | Detectado    | El escaneo completa el Three-Way Handshake, enviando el SYN necesario.                      |
| Tráfico HTTP/SSH       | Ignorado     | Al filtrar solo por SYN, el tráfico de datos ya establecido no genera alertas innecesarias. |
| Escaneo Sigiloso (-T0) | No detectado | El atacante espacia tanto los paquetes que no supera el umbral de 10/10s.                   |
| ICMP (Ping)            | Filtrado     | Corregido el "flaw" inicial donde los pings generaban ruido; ahora solo se vigila TCP.      |

Inicialmente el motor de detección era demasiado sensible y alertaba con paquetes ICMP (pings). Refiné la lógica para centrarme exclusivamente en el TCP Three-Way Handshake (SYN phase), reduciendo los falsos positivos.

## 🧠 Stack Tecnológico
* **Lenguaje:** Python3.
* **Librería principal:** `Scapy` (Packet Manipulation Toolkit)
* **Lógica:** `Defaultdict` para optimización de memoria y time para ventanas de correlación.

## Setup & Entorno Seguro
Para garantizar la estabilidad del sistema y la gestión limpia de dependencias, el proyecto se ejecuta en un entorno virtual (venv):
```bash
python3 -m venv venv
source venv/bin/activate
pip install scapy
```
Nota: Se requiere ejecución con privilegios (sudo) para que Scapy pueda poner la interfaz de red en modo promiscuo y realizar el sniffing de paquetes.

## 📈 Próximos Pasos (Roadmap)
* **[ ] Detección de Escaneos Lentos:** Implementar persistencia de datos para detectar escaneos tipo -T0 (Slowloris/Stealth).
* **[ ] Enriquecimiento con Threat Intelligence:** Integración con la API de AbuseIPDB o VirusTotal para calificar automáticamente la reputación de las IPs que activan las alertas.
* **[ ] PCAP Export:** Función para volcar automáticamente el tráfico sospechoso a un archivo .pcap para análisis forense posterior en Wireshark.

## 📸 Demostración de Alertas
- Resumen simple de un paquete.
  <img width="1175" height="662" alt="packet_summary" src="https://github.com/user-attachments/assets/525cc985-86f1-4190-9c32-7ff10cf28962" />

- Filtro de SYN packs
  <img width="1589" height="767" alt="syn_filter" src="https://github.com/user-attachments/assets/f31d3c38-563c-479d-880a-ccf3b35f1d29" />

- Falsos positivos
  <img width="610" height="304" alt="false_positives" src="https://github.com/user-attachments/assets/17f18277-9938-478b-9e05-fca7acf3877b" />




