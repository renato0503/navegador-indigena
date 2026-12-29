# Política de Segurança

O **Navegador Indígena** adota isolamento estrito de segurança no Electron:

- Interface interna com CSP `default-src 'none'` (sem acesso direto à rede).
- Abas externas executadas em sandbox (`sandbox: true`, `contextIsolation: true`, `nodeIntegration: false`) na partição isolada `persist:web`, sem permissões concedidas por padrão.
- Verificação obrigatória de hashes SHA-256 em pacotes `.nipack` e nos arquivos de Release (`SHA256SUMS.txt`).

## Como relatar uma vulnerabilidade

Se você encontrar uma falha de segurança, **não abra uma issue pública** com detalhes exploráveis. Use o recurso **Security Advisories** do GitHub neste repositório ou entre em contato diretamente com a coordenação para correção responsável antes da divulgação.
