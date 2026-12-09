# TRL Patrimonio

| Campo | Valor |
| --- | --- |
| Responsable de producto | Raúl Atienza |
| Repositorio privado | [ratienza/trl-patrimonio](https://github.com/ratienza/trl-patrimonio) |
| Entorno | Nexus, Docker Compose, origen local verificado |
| Origen | HTTP en el puerto 8194, limitado a loopback |
| Aplicación | [Patrimonio](https://patrimonio.thereplicantlab.com/) · [Launch TRL](https://launch.thereplicantlab.com/) |
| Acceso | Cloudflare Access con Google, restringido al titular, y PIN de la aplicación |
| Datos | Demostración sin conexión a los datos de Cartera ni de CryptoWallet |

Dashboard de consulta con saldo consolidado, atribución de P&G y fichas de cash, inversiones y cripto. Los gráficos muestran la evolución de saldos. El ojo oculta valores y gráficos y la rueda abre el cambio de PIN.

La tarjeta de acceso usa seis casillas y permite pegar el PIN o introducirlo en un solo campo. En escritorio muestra el logo TRL en relieve y en móvil usa el isotipo plano, como Cartera Estratégica. El panel usa los logotipos oficiales para cada tema y tamaño.

Al introducir el PIN provisional, la aplicación abre la pantalla para elegir y confirmar un PIN personal de seis dígitos. Después se entra con el PIN personal. La sesión dura 24 horas desde el inicio de sesión. Cambiar el PIN desde la rueda invalida las sesiones anteriores. El estado de autenticación se conserva entre despliegues. El manifiesto permite añadir la app a la pantalla de inicio o instalarla desde un navegador compatible.

La ruta del túnel en Nexus exige un token de Cloudflare Access para Patrimonio. Una visita anónima redirige a la puerta de Google y una sesión autorizada llega al formulario PIN. Las instrucciones de despliegue, operación y reversión están en el repositorio de la aplicación. La integración con datos reales queda pendiente de una salida autorizada y de reconciliar duplicados.
