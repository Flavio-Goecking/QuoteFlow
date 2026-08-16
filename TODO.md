# QuoteFlow — TODO

## Antes do deploy

- [ ] Configurar `SECRET_KEY` por variável de ambiente.
- [ ] Configurar `DATABASE_URL` para PostgreSQL/Neon.
- [ ] Instalar e registrar `gunicorn` em `requirements.txt`.
- [ ] Instalar e registrar `psycopg2-binary` em `requirements.txt`.
- [ ] Executar as migrations no PostgreSQL com `flask --app app db upgrade`.
- [ ] Criar uma rota simples de health check.
- [ ] Configurar GitHub Actions para validar a aplicação.
- [ ] Criar o Web Service gratuito no Render.
- [ ] Configurar o Render para publicar somente após o CI passar.
- [ ] Testar cadastro de cliente, localização e criação de orçamento em produção.

## Segurança e qualidade

- [ ] Adicionar proteção CSRF aos formulários.
- [ ] Substituir `except Exception` por tratamento de erros específicos do SQLAlchemy.
- [ ] Criar testes automatizados para clientes e orçamentos.
- [ ] Validar no backend todos os campos recebidos dos formulários.
- [ ] Adicionar página e tratamento para erros 404 e 500.

## Orçamentos

- [ ] Criar página de detalhes do orçamento.
- [ ] Editar orçamento e seus itens.
- [ ] Excluir orçamento com confirmação.
- [ ] Implementar status: `draft`, `sent`, `approved` e `rejected`.
- [ ] Adicionar moeda ao orçamento.
- [ ] Formatar valores monetários conforme a moeda.
- [ ] Gerar PDF profissional.
- [ ] Permitir download do PDF.
- [ ] Futuramente enviar o orçamento por e-mail.

## Clientes e localização

- [ ] Ampliar a lista de países disponível no cadastro.
- [ ] Decidir se endereço, bairro, número e complemento serão armazenados.
- [ ] Adicionar cache ou limite de chamadas às APIs de localização.
- [ ] Mostrar qual provedor retornou a localização: ViaCEP ou Zippopotam.us.

## Melhorias de produto

- [ ] Criar autenticação de usuário.
- [ ] Impedir que usuários diferentes acessem os mesmos clientes e orçamentos.
- [ ] Criar dashboard com quantidade e valor dos orçamentos.
- [ ] Adicionar pesquisa e paginação de clientes.
- [ ] Adicionar pesquisa e filtros de orçamentos.
- [ ] Melhorar acessibilidade e navegação por teclado nos modais.
- [ ] Adicionar README com imagens, instalação local e link da aplicação.

## Comandos recorrentes

### Criar uma migration

```powershell
flask --app app db migrate -m "Describe the change"
flask --app app db upgrade
```

### Rodar localmente

```powershell
flask --app app run --debug
```

### Versionar alterações

```powershell
git add .
git commit -m "Describe the change"
git push
```
