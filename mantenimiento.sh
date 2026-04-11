#!/bin/bash
echo "🧹 Iniciando mantenimiento de ASTRONEXUS..."
# Eliminar archivos temporales de descargas
rm -f /sdcard/Download/*.tmp
rm -f /sdcard/Download/*.chck
# Sincronizar cambios finales
git add .
git commit -m "MAINTENANCE: Limpieza de sistema y sincronización diaria"
git push
echo "✅ Sistema optimizado y respaldado."
