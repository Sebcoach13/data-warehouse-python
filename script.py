#import de la bibliothèque 'requests'
import requests

# fonction de récupération méteo
def recuperer_meteo(ville):
    #clé test 
    api_key = "METEO_API_KEY_DE_TEST" 
    
    #adresse de l'api OpenWeatherMap
    url = f"http://api.openweathermap.org/data/2.5/weather?q={ville}&appid={api_key}&units=metric"
    print(f"-> Tentative de récupération pour : {ville}")

    #envoie de la requete sur le net et attente de réponse
    reponse = requests.get(url)

    #trasformation de la réponse recue format JSON
    donnees = reponse.json()

    if donnees.get("cod") == 401:
        print("clé API non active pour l'instant. utilisation  de fausses données " )
        donnees = {
            "cod": 200,
            "main": {"temp": 18.5, "humidity": 65},
            "weather": [{"main": "Clouds"}]
        }

        if donnees.get("cod") == 200:
            temperature = donnees["main"]["temp"]
            humidite = donnees["main"]["humidity"]
            temps_general = donnees["weather"][0]["main"]
        
        infos_nettoyees = {
            "ville": ville,
            "temperature": temperature,
            "humidite": humidite,
            "meteo": temps_general
        }
        return infos_nettoyees
    else:
        print(f"Erreur : {donnees.get('message')}")
        return None


#test
#appelle de la fonction 
ville_test = "Paris"
resultat_meteo = recuperer_meteo(ville_test)

print("Voici la réponse serveur : ")
print(resultat_meteo )