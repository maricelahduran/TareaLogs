# Contexto del proyecto ReqFlow

## Objetivo general
ReqFlow es un proyecto educativo cuyo propósito es convertir un requisito en texto libre en tres artefactos secuenciales:

1. Historia de usuario
2. Casos de prueba
3. Recomendación arquitectónica

## Flujo del sistema
El proceso sigue un pipeline en tres etapas:

- Product Owner: transforma el requisito en una historia de usuario.
- QA: analiza la historia y genera casos de prueba.
- Arquitectura: utiliza la historia y los casos de prueba para proponer una solución técnica.

## Arquitectura propuesta
El proyecto está pensado con una arquitectura en capas y patrones de diseño como:

- Pipeline: coordina la secuencia de pasos.
- Strategy: cada skill expone una interfaz común.
- Template Method: la lógica base se comparte en una clase base.
- Proxy: el acceso a la IA queda encapsulado en un cliente dedicado.

## Comportamiento esperado
El sistema debe poder funcionar incluso si la IA no está disponible, degradando de forma elegante mediante respuestas de ejemplo o mocks.

## Estructura del repositorio
- docs/: documentación guía del proyecto.
- .github/instructions/: reglas del proyecto para asistentes de IA.
- README.md: visión general y punto de entrada del aprendizaje.

## Valor del proyecto
Este repositorio sirve como guía para aprender a construir una aplicación que orquesta la generación de artefactos de requisitos con ayuda de inteligencia artificial, manteniendo un diseño limpio y extensible.
