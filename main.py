from extract.ejecucion_extrac import BukDataExtractor
from transform.ejecucion_tranform import DataTransformer

def main():
    extractor = BukDataExtractor()
    extractor.ejecucion_extrac()

    transformer = DataTransformer()
    transformer.run_all()

if __name__ == "__main__":
    main()

