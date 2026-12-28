"""Testes unitários e de interface para a versão bootstrap (Fase F0)."""
import inspect
from pathlib import Path
import sys

from streamlit.testing.v1 import AppTest

import app
from config import settings

APP_PATH = Path(__file__).resolve().parent.parent / "app.py"


def test_settings_have_expected_defaults() -> None:
    assert settings.app_title == "RAG Document Assistant"
    assert settings.top_k > 0


def test_placeholder_functions_do_not_accept_history_or_call_external_services() -> None:
    sig = inspect.signature(app.process_question)
    assert list(sig.parameters.keys()) == ["question"]

    pipeline_state = app.initialize_pipeline()
    assert pipeline_state["status"] == "not_implemented"

    result = app.process_question("O que é um robô industrial?")
    assert "ainda não foi implementado" in result["answer"]
    assert result["references"] == []
    assert result["metrics"] == {}
    assert result["retrieved_chunks"] == []


def test_streamlit_bootstrap_ui_placeholders_and_visual_history() -> None:
    at = AppTest.from_file(APP_PATH).run()
    assert not at.exception
    assert any("Versão bootstrap" in w.value for w in at.warning)
    assert at.session_state["visual_messages"] == []

    # Envia uma pergunta e verifica histórico visual + resposta placeholder
    at.chat_input[0].set_value("Quais são os componentes de um robô?").run()
    assert not at.exception
    messages = at.session_state["visual_messages"]
    assert len(messages) == 2
    assert messages[0] == {"role": "user", "content": "Quais são os componentes de um robô?"}
    assert messages[1]["role"] == "assistant"
    assert "ainda não foi implementado" in messages[1]["content"]

    # Confirma que nenhum SDK externo (Gemini, Pinecone, Ragas) foi carregado
    loaded_prefixes = ("google.genai", "pinecone", "ragas")
    assert not any(
        mod_name.startswith(loaded_prefixes) for mod_name in sys.modules
    )

    # Testa botão de limpar conversa na barra lateral
    at.sidebar.button[0].click().run()
    assert not at.exception
    assert at.session_state["visual_messages"] == []

