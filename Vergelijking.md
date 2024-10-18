# Vergelijking van de technologien

## Voordelen van elasticsearch
- Zoekfunctionaliteit: Elasticsearch is geoptimaliseerd voor snelle zoekopdrachten, wat handig is voor het analyseren van grote hoeveelheden gegevens.

- Visualisatie: In combinatie met tools zoals Kibana kunnen gebruikers eenvoudig dashboards creëren om inzichten te visualiseren.


## Nadelen van elasticsearch

- Beperkingen in Data Processing: Logstash is voornamelijk een logverzamelaar en biedt minder mogelijkheden voor complexe gegevensverwerking in vergelijking met Spark.

- Schaalbaarheid: Voor zeer grote datastromen kan het een uitdaging zijn om Logstash te schalen.

- Latency: Er kan vertraging optreden bij het verwerken en indexeren van gegevens.


## Voordelen van structured streaming
- Real-time verwerking: Structured Streaming biedt de mogelijkheid om gegevens in real-time te verwerken, wat handig is voor toepassingen die snelle inzichten vereisen.

- Schaalbaarheid: Spark is zeer schaalbaar en kan grote hoeveelheden gegevens verwerken door zijn gedistribueerde architectuur.

- Complexe gegevensverwerking: Spark biedt uitgebreide mogelijkheden voor complexe transformaties en bewerkingen op streaming data.

## Nadelen van structured streaming

- Beperkte visualisatiemogelijkheden: Spark Structured Streaming heeft geen ingebouwde visualisatietools zoals Kibana bij Elasticsearch.

- Resource-intensief: Omdat Spark een gedistribueerde omgeving is, kan het veel rekenkracht en geheugen vereisen, vooral bij het verwerken van grote hoeveelheden data. Dit kan leiden tot hogere kosten voor hardware en cloud-resources, vergeleken met lichtere oplossingen zoals Logstash en Elasticsearch.