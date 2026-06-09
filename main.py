import sys
from data_structures import Queue, Stack, LinkedList
from api import get_weather_data
from risk_analysis import calculate_risk
from algorithms import merge_sort, binary_search
from storage import save_history, load_history

def main():
    print("="*50)
    print("🌱 AGROCLIMATE AI - Monitoramento de Risco Agrícola")
    print("="*50)

    # Inicializar Estruturas de Dados
    menu_stack = Stack()
    processing_queue = Queue()
    alerts_list = LinkedList()
    
    # Carregar histórico
    history = load_history()
    
    def save_current_state(action_name):
        state = {
            "action_name": action_name,
            "queue": list(processing_queue.items),
            "history": list(history),
            "alerts": alerts_list.get_all()
        }
        menu_stack.push(state)
        
    
    while True:
        print("\n--- MENU PRINCIPAL ---")
        print("1. Adicionar cidade na fila de processamento")
        print("2. Processar fila (Buscar dados climáticos)")
        print("3. Visualizar histórico completo")
        print("4. Ordenar histórico por risco (Merge Sort)")
        print("5. Buscar cidade no histórico (Busca Binária)")
        print("6. Ver alertas ativos")
        print("7. Desfazer última navegação (Pilha)")
        print("0. Sair")
        
        choice = input("Escolha uma opção: ")
        
        if choice == "0":
            save_history(history)
            print("Saindo... Histórico salvo.")
            break
            
        elif choice == "1":
            city = input("Digite o nome da cidade/fazenda: ").strip()
            if city:
                save_current_state("Adicionar cidade na fila")
                processing_queue.enqueue(city)
                print(f"[{city}] adicionada na fila de processamento. (Tamanho da fila: {len(processing_queue)})")
                
        elif choice == "2":
            if processing_queue.is_empty():
                print("A fila está vazia. Adicione cidades primeiro (Opção 1).")
                continue
                
            save_current_state("Processar fila")
            print("\nProcessando fila...")
            while not processing_queue.is_empty():
                city = processing_queue.dequeue()
                print(f"Buscando dados para: {city}...")
                weather = get_weather_data(city)
                
                # Regras de Negócio e Risco
                risk = calculate_risk(weather)
                
                record = {
                    "city": weather["city"],
                    "temp": weather.get("temp"),
                    "humidity": weather.get("humidity"),
                    "description": weather.get("description"),
                    "score": risk["score"],
                    "level": risk["level"]
                }
                
                # Tratar mock/error label
                if weather.get("mocked"):
                    record["note"] = "Mocked Data / API Limit"
                    
                history.append(record)
                print(f"✓ Dados de {city} obtidos: Score de Risco: {risk['score']} ({risk['level']})")
                
                # Se for risco alto, joga na lista ligada de Alertas
                if risk["score"] >= 70:
                    alerts_list.append(record)
                    print(f"⚠️  ALERTA CADASTRADO PARA {city}!")
                    
            save_history(history)
            
        elif choice == "3":
            print("\n--- HISTÓRICO ---")
            if not history:
                print("Nenhum registro encontrado.")
            else:
                for idx, record in enumerate(history, 1):
                    print(f"{idx}. {record['city']} - Risco: {record['score']} ({record['level']}) - Temp: {record['temp']}°C")

        elif choice == "4":
            save_current_state("Ordenar histórico")
            print("\nOrdenando histórico pelo Score de Risco (Maior para o Menor)...")
            history = merge_sort(history, key_func=lambda x: x["score"], reverse=True)
            print("Ordenação concluída (Merge Sort). Use a Opção 3 para ver.")

        elif choice == "5":
            target = input("Digite o nome exato da cidade para buscar: ").strip()
            # Ordena por nome antes da busca binária
            history_by_name = merge_sort(history, key_func=lambda x: x["city"].lower())
            
            result = binary_search(history_by_name, target.lower(), key_func=lambda x: x["city"].lower())
            if result:
                print("\n✅ CIDADE ENCONTRADA:")
                print(result)
            else:
                print("\n❌ Cidade não encontrada no histórico.")
                
        elif choice == "6":
            print("\n--- ALERTAS ATIVOS (Lista Ligada) ---")
            alerts = alerts_list.get_all()
            if not alerts:
                print("Nenhum alerta crítico ativo no momento.")
            else:
                for alert in alerts:
                    print(f"⚠️ {alert['city']} - RISCO CRÍTICO: {alert['score']}")

        elif choice == "7":
            last_state = menu_stack.pop()
            if last_state:
                processing_queue.items = list(last_state["queue"])
                history = list(last_state["history"])
                
                alerts_list.clear()
                for alert in last_state["alerts"]:
                    alerts_list.append(alert)
                    
                save_history(history)
                print(f"Desfez a ação: '{last_state['action_name']}'. Estado anterior restaurado com sucesso.")
            else:
                print("Não há ações para desfazer no histórico.")
                
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nSaindo inesperadamente...")
        sys.exit(0)
