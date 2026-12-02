import pandas as pd

LF = pd.read_csv('L&F.csv', index_col=0)
uid = input("Enter the user id: ")
pid = input("Enter the password: ")

if uid == 'Priyansh' and pid == 'Saxena':
    while True:
        print('''
************************************************************
*                                                          *
*  ██╗      ██████╗ ███████╗████████╗                      *
*  ██║     ██╔═══██╗██╔════╝╚══██╔══╝                      *
*  ██║     ██║   ██║███████╗   ██║                         *
*  ██║     ██║   ██║╚════██║   ██║                         *
*  ███████╗╚██████╔╝███████║   ██║                         *
*  ╚══════╝ ╚═════╝ ╚══════╝   ╚═╝                         *
*                                                          *
*             AND                                          *
*                                                          *
*  ███████╗ ██████╗ ██╗   ██╗███╗   ██╗██████╗             *
*  ██╔════╝██╔═══██╗██║   ██║████╗  ██║██╔══██╗            *
*  █████╗  ██║   ██║██║   ██║██╔██╗ ██║██║  ██║            *
*  ██╔══╝  ██║   ██║██║   ██║██║╚██╗██║██║  ██║            *
*  ██║     ╚██████╔╝╚██████╔╝██║ ╚████║██████╔╝            *
*  ╚═╝      ╚═════╝  ╚═════╝ ╚═╝  ╚═══╝╚═════╝             *
*                                                          *
*                                                          *
*                                                          *
*             COLLEGE ITEM RECOVERY SYSTEM                 *
*                                                          *
************************************************************
                 Enter Your Choice (1 - 8)
                 1) Add New Record
                 2) Remove Record
                 3) Update Record
                 4) Search Record
                 5) Sort Records
                 6) Display All Records
                 7) Display Records by Status
                 8) Exit
''')

        records = pd.read_csv('LostAndFound.csv', index_col=0, dtype=str,
                              keep_default_na=False)
        records.index = records.index.astype(str).str.upper()
        statuses = ['Reported', 'Under review', 'Waiting for owner', 'Claimed', 'Returned']

        
        if '201' in records.index and records.loc['201', 'Report_Type'] == 'Water bottle':
            if records.loc['201', 'Status'] == 'Lost':
                details = records.loc['201', 'Item_Description'].strip(' ,')
                records.loc['201', 'Item_Description'] = 'Water bottle (' + details + ')'
                records.loc['201', 'Report_Type'] = 'Lost'
                records.loc['201', 'Status'] = 'Reported'

        ch = input('Enter Your Choice (1 - 8): ').strip()
        save = False

        if ch == '1':
            rid = input('Enter Record ID: ').strip().upper()
            if not rid:
                print('Enter a record ID.')
            elif rid in records.index:
                print('Record with this ID already exists.')
            else:
                report_type = input('Enter Report Type (Lost/Found): ').strip().title()
                if report_type in ['Lost', 'Found']:
                    description = input('Enter Item Description: ').strip()
                    color = input('Enter Color or Identifying Feature: ').strip()
                    category = input('Enter Category: ').strip()
                    location = input('Enter Last Seen or Found Location: ').strip()
                    date = input('Enter Date Reported (DD-MM-YYYY): ').strip()
                    name = input('Enter Reporter Name: ').strip()
                    email = input('Enter Reporter Email: ').strip()
                    date = pd.to_datetime(date.replace('/', '-'), format='%d-%m-%Y',
                                          errors='coerce')
                    if not all([description, color, category, location, name, email]):
                        print('Please fill in every field.')
                    elif pd.isna(date):
                        print('Please enter a valid date.')
                    else:
                        status = 'Reported' if report_type == 'Lost' else 'Waiting for owner'
                        records.loc[rid] = [report_type, description, color, category,
                                            location, date.strftime('%d-%m-%Y'),
                                            name, email, status]
                        save = True
                else:
                    print('Please enter Lost or Found.')

        elif ch == '2':
            rid = input('Enter Record ID to Remove: ').strip().upper()
            if rid in records.index:
                print(records.loc[rid].to_string())
                confirm = input('Delete this record? (Y/N): ').strip().lower()
                if confirm == 'y':
                    records = records.drop(rid)
                    save = True
                else:
                    print('Deletion cancelled.')
            else:
                print('Record ID not found.')

        elif ch == '3':
            rid = input('Enter Record ID to Update: ').strip().upper()
            if rid in records.index:
                print(records.loc[rid].to_string())
                columns = list(records.columns)
                for number, column in enumerate(columns, start=1):
                    print(number, column.replace('_', ' '))
                field = input('Choose the field to update: ').strip()
                if field in [str(number) for number in range(1, len(columns) + 1)]:
                    column = columns[int(field) - 1]
                    if column == 'Report_Type':
                        print('Lost / Found')
                    elif column == 'Status':
                        print(' / '.join(statuses))
                    elif column == 'Date_Reported':
                        print('Use DD-MM-YYYY.')
                    value = input('Enter New Value: ').strip()
                    if column == 'Report_Type':
                        value = value.title()
                        valid = value in ['Lost', 'Found']
                    elif column == 'Status':
                        value = value.capitalize()
                        valid = value in statuses
                    elif column == 'Date_Reported':
                        date = pd.to_datetime(value.replace('/', '-'), format='%d-%m-%Y',
                                              errors='coerce')
                        valid = pd.notna(date)
                        if valid:
                            value = date.strftime('%d-%m-%Y')
                    else:
                        valid = bool(value)

                    if valid:
                        records.loc[rid, column] = value
                        save = True
                    else:
                        print('Invalid value. Please try again.')
                else:
                    print('Invalid field choice.')
            else:
                print('Record ID not found.')

        elif ch == '4':
            print('1) Record ID  2) Description  3) Category  4) Location')
            field = input('Search By: ').strip()
            search_columns = {'2': 'Item_Description', '3': 'Category',
                              '4': 'Last_Seen_or_Found_Location'}
            if field == '1' or field in search_columns:
                keyword = input('Enter Search Text: ').strip()
                if not keyword:
                    print('Enter a search term.')
                else:
                    if field == '1':
                        result = records[records.index == keyword.upper()]
                    else:
                        column = search_columns[field]
                        result = records[records[column].str.contains(
                            keyword, case=False, regex=False)]
                    print('No records found.' if result.empty else result.to_string())
            else:
                print('Invalid search choice.')

        elif ch == '5':
            print('1) Date Reported  2) Description  3) Category  4) Status')
            field = input('Sort By: ').strip()
            sort_columns = {'1': 'Date_Reported', '2': 'Item_Description',
                            '3': 'Category', '4': 'Status'}
            if field in sort_columns:
                order = input('1) Ascending  2) Descending: ').strip()
                if order in ['1', '2']:
                    column = sort_columns[field]
                    if column == 'Date_Reported':
                        values = pd.to_datetime(
                            records[column].str.replace('/', '-', regex=False),
                            format='%d-%m-%Y', errors='coerce')
                    else:
                        values = records[column].str.lower()
                    ids = values.sort_values(ascending=order == '1').index
                    print(records.loc[ids].to_string())
                else:
                    print('Invalid sort order.')
            else:
                print('Invalid sort choice.')

        elif ch == '6':
            print(records.to_string())
            print('Original records:', len(LF))
            print('Current records:', len(records))
            extra = input('1) Summary Report  2) Chart  Enter) Continue: ').strip()
            if extra == '1':
                for column in ['Report_Type', 'Status']:
                    print('\n' + column.replace('_', ' '))
                    counts = pd.DataFrame({
                        'Original': LF[column].value_counts(),
                        'Current': records[column].value_counts()
                    }).fillna(0).astype(int)
                    print(counts.to_string())
            elif extra == '2':
                try:
                    import matplotlib.pyplot as plt
                except ImportError:
                    print('Install matplotlib to display the chart.')
                else:
                    if records.empty:
                        print('No records to plot.')
                    else:
                        records['Report_Type'].value_counts().plot(kind='bar',
                                                                    rot=0)
                        plt.title('Lost and Found Reports')
                        plt.ylabel('Number of Records')
                        plt.tight_layout()
                        plt.show()
                        plt.close()
            continue

        elif ch == '7':
            print(' / '.join(statuses))
            status = input('Enter Status: ').strip().capitalize()
            if status in statuses:
                result = records[records['Status'] == status]
                print('No records found.' if result.empty else result.to_string())
            else:
                print('Invalid status.')

        elif ch == '8':
            print('Thanks for using our Lost and Found System.                   Exiting..........')
            break

        else:
            print('Incorrect choice. Enter a number from 1 to 8.')

        if save:
            records.to_csv('LostAndFound.csv')
            print('Change saved.')

        input('Press Enter to Continue')

else:
    print('Invalid user id or password. Please try again.')
