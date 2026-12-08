# TRL Patrimonio

| Campo | Valor |
| --- | --- |
| Responsable de producto | Raúl Atienza |
| Repositorio privado | [ratienza/trl-patrimonio](https://github.com/ratienza/trl-patrimonio) |
| Entorno | Nexus, Docker Compose, origen local verificado |
| Origen | HTTP en el puerto 8194, limitado a loopback |
| Hostname previsto | patrimonio.thereplicantlab.com |
| Acceso | Cloudflare Access privado previsto y PIN de la aplicación |
| Datos | Demostración sin conexión a los datos de Cartera ni de CryptoWallet |

Dashboard de consulta con saldo consolidado, atribución de P&G y fichas de cash, inversiones y cripto. Los gráficos muestran la evolución de saldos. El ojo oculta valores y gráficos y la rueda abre el cambio de PIN.

Al entrar por primera vez, el servidor exige sustituir el PIN provisional por otro de seis dígitos. El estado de autenticación es privado y duradero entre despliegues. El manifiesto permite añadir un acceso directo como app en un navegador compatible.

La publicación externa requiere verificar el bloqueo anónimo de Cloudflare Access y el acceso autorizado al formulario. Las instrucciones de despliegue, operación y reversión están en el repositorio de la aplicación. La integración con datos reales queda pendiente de una salida autorizada y de reconciliar duplicados.
