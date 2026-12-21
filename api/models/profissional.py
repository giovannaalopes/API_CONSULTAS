#crud de profissional

import api.models.consultas as consultas

def criar_profissional(profissional):
    nome_social = profissional.get("nome_social")
    profissao = profissional.get("profissao")
    endereco = profissional.get("endereco")
    contato = profissional.get("contato")
    consultas.criar_profissional(nome_social, profissao, endereco, contato)

def obter_profissional(id):
    return consultas.obter_profissional(id)

def atualizar_profissional(id, dados):
    nome_social = dados.get("nome_social")
    profissao = dados.get("profissao")
    endereco = dados.get("endereco")
    contato = dados.get("contato")
    consultas.atualizar_profissional(id, nome_social, profissao, endereco, contato)

def excluir_profissional(id):
    consultas.excluir_profissional(id)