def log_issue(issue):
    with open('../data/sample_data.json', 'a', encoding='utf-8') as f:
        f.write(issue + '\n')
    print(f'Инцидент сохранен: {issue}')
