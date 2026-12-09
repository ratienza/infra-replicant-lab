# TRL Patrimonio

| Campo | Valor |
| --- | --- |
| Responsable de producto | Raúl Atienza |
| Repositorio privado | [ratienza/trl-patrimonio](https://github.com/ratienza/trl-patrimonio) |
| Entorno | Nexus, Docker Compose, origen local verificado |
| Origen | HTTP en el puerto 8194, limitado a loopback |
| Aplicación | [Patrimonio](https://patrimonio.thereplicantlab.com/) · [Launch TRL](https://launch.thereplicantlab.com/) |
| Acceso | Cloudflare Access con Google, restringido al titular, y PIN de la aplicación |
| Datos | Cortes reales de Cartera Estratégica y CryptoWallet en Nexus. Lectura cada cinco minutos |

Dashboard de consulta con saldo consolidado, atribución de P&G y fichas de cash, inversiones y cripto. La portada incluye la aportación gráfica de Cash, Inversiones y Cripto a la P&G, la composición con pesos y minigráficos y el evolutivo con selección de período, saldo y variación. Cartera muestra su histórico y la distribución de inversiones. El gráfico del cash usa los movimientos del libro. El evolutivo completo conserva sus cortes observados y añade una referencia parcial Cartera + BTC. CryptoWallet permite conmutar USD/EUR en tarjetas, gráficos y distribuciones con la referencia BCE aplicable. La pestaña incluye el valor diario del inventario BTC conciliado con cierres Kraken y las compras menos ventas registradas por activo. El diario anterior de BTC se muestra en unidades como variación registrada independiente del inventario conciliado. Los importes, porcentajes y ejes usan agrupación española de miles. El ojo oculta valores y gráficos y la rueda abre el cambio de PIN.

La tarjeta de acceso usa seis casillas y permite pegar el PIN o introducirlo en un solo campo. En escritorio muestra el logo TRL en relieve y en móvil usa el isotipo plano, como Cartera Estratégica. El panel usa los logotipos oficiales para cada tema y tamaño.

Al introducir el PIN provisional, la aplicación abre la pantalla para elegir y confirmar un PIN personal de seis dígitos. Después se entra con el PIN personal. La sesión dura 24 horas desde el inicio de sesión. Cambiar el PIN desde la rueda invalida las sesiones anteriores. El estado de autenticación se conserva entre despliegues. El manifiesto permite añadir la app a la pantalla de inicio o instalarla desde un navegador compatible.

La ruta del túnel en Nexus exige un token de Cloudflare Access para Patrimonio. Una visita anónima redirige a la puerta de Google y una sesión autorizada llega al formulario PIN. Las instrucciones de despliegue, operación y reversión están en el repositorio de la aplicación. Patrimonio consolida en EUR cuando dispone de valoración completa y las custodias de ambos orígenes son distintas. Mantiene Indexa como cuenta agregada y las stablecoins de CryptoWallet como liquidez. Cada fuente conserva su fecha y cobertura. Los importes quedan detrás de Google y del PIN y las bases de origen se consultan en modo lectura.
