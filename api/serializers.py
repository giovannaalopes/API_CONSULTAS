from django.utils import timezone
from rest_framework import serializers
from models import Consulta, Profissional


class ProfissionalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profissional
        fields = ["id", "nome_social", "profissao", "endereco", "contato"]

    def validate_nome_social(self, value):
        value = value.strip()
        if len(value) < 2:
            raise serializers.ValidationError("O nome social deve ter pelo menos 2 caracteres.")
        return value

    def validate_profissao(self, value):
        return value.strip()

    def validate_endereco(self, value):
        return value.strip()

    def validate_contato(self, value):
        value = value.strip()
        if len(value) < 5:
            raise serializers.ValidationError("Informe um contato válido.")
        return value


class ConsultaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Consulta
        fields = ["id", "data", "profissional"]

    def validate_data(self, value):
        if value < timezone.now():
            raise serializers.ValidationError("A data da consulta não pode estar no passado.")
        return value