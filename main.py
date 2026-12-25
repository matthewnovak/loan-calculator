"""
-------------------------------------------------------
Main File
-------------------------------------------------------
Author:  Matthew Novak
ID:      261003734
Email:   nova3734@mylaurier.ca
__updated__ = "2026-12-21"
-------------------------------------------------------
"""
# Imports
from nicegui import ui
import functions
import os

ui.page_title('Monthly Loan Payment Calculator')

# Light, clean page styling
ui.query('body').style('background-color: #f5f5f5;')

with ui.column().classes('w-full max-w-4xl mx-auto p-6 gap-6'):
    # Header
    with ui.column().classes('gap-1'):
        ui.label('Monthly Loan Payment Calculator').classes('text-3xl font-bold text-slate-800')
        ui.label('Enter your loan details below to generate your monthly payment and schedule.').classes('text-slate-500')

    # Input Card
    with ui.card().classes('w-full p-6 shadow-sm'):
        with ui.grid(columns=2).classes('w-full gap-4'):
            name_input = ui.input('Borrower Name', value='John Doe').classes('w-full')
            principal_input = ui.number('Principal Amount ($)', value=25000.00, min=1, format='%.2f').classes('w-full')
            rate_input = ui.number('Annual Interest Rate (%)', value=5.5, min=0, max=100, step=0.1, format='%.2f').classes('w-full')
            periods_input = ui.number('Payment Periods (Months)', value=60, min=1, step=1, format='%.0f').classes('w-full')

        with ui.row().classes('w-full justify-end mt-4 gap-3'):
            download_btn = ui.button('Download data.txt', icon='download', on_click=lambda: ui.download(functions.DATA_FILE)).props('outline')
            download_btn.disable()
            calc_btn = ui.button('Calculate Schedule', icon='calculate').props('color=primary')

    # Summary Metrics (Hidden until calculated)
    with ui.row().classes('w-full gap-4') as summary_row:
        summary_row.set_visibility(False)
        with ui.card().classes('flex-1 p-4 bg-blue-50 border border-blue-100'):
            ui.label('Monthly Payment').classes('text-sm font-medium text-blue-600')
            monthly_pmt_label = ui.label('$0.00').classes('text-2xl font-bold text-slate-800')

        with ui.card().classes('flex-1 p-4 bg-slate-50 border border-slate-200'):
            ui.label('Total Interest Paid').classes('text-sm font-medium text-slate-500')
            total_interest_label = ui.label('$0.00').classes('text-2xl font-bold text-slate-800')

        with ui.card().classes('flex-1 p-4 bg-slate-50 border border-slate-200'):
            ui.label('Total Cost of Loan').classes('text-sm font-medium text-slate-500')
            total_cost_label = ui.label('$0.00').classes('text-2xl font-bold text-slate-800')

    # Schedule Table Card
    with ui.card().classes('w-full p-6 shadow-sm') as table_card:
        table_card.set_visibility(False)
        ui.label('Amortization Schedule').classes('text-xl font-semibold text-slate-800 mb-2')
        columns = [
            {'name': 'month', 'label': 'Month', 'field': 'month', 'align': 'left', 'sortable': True},
            {'name': 'principal_paid', 'label': 'Principal Paid ($)', 'field': 'principal_paid', 'align': 'right'},
            {'name': 'interest_paid', 'label': 'Interest Paid ($)', 'field': 'interest_paid', 'align': 'right'},
            {'name': 'remaining_balance', 'label': 'Remaining Balance ($)', 'field': 'remaining_balance', 'align': 'right'},
        ]
        schedule_table = ui.table(columns=columns, rows=[], pagination=12).classes('w-full')

    # Button Click Logic
    def run_calculator():
        if not principal_input.value or principal_input.value <= 0:
            ui.notify('Please enter a valid principal amount.', type='negative')
            return
        if not periods_input.value or periods_input.value < 1:
            ui.notify('Please enter at least 1 payment period.', type='negative')
            return

        principal = float(principal_input.value)
        annual_rate_decimal = float(rate_input.value or 0) / 100.0
        periods = int(periods_input.value)
        borrower = name_input.value.strip() or 'Borrower'

        # Call your exact functions from functions.py
        monthly_rate = functions.interest_rate(annual_rate_decimal)
        monthly_pmt = functions.find_monthly_pmt(principal, periods, monthly_rate)
        rows = functions.calculate_payment_iterations(principal, monthly_pmt, periods, borrower, monthly_rate)

        # Update summary metrics
        total_interest = sum(r['interest_paid'] for r in rows)
        total_cost = principal + total_interest

        monthly_pmt_label.set_text(f'${monthly_pmt:,.2f}')
        total_interest_label.set_text(f'${total_interest:,.2f}')
        total_cost_label.set_text(f'${total_cost:,.2f}')

        # Update table and reveal results
        schedule_table.rows = rows
        schedule_table.update()
        summary_row.set_visibility(True)
        table_card.set_visibility(True)
        download_btn.enable()
        ui.notify('Schedule calculated and saved to data.txt!', type='positive')

    calc_btn.on_click(run_calculator)

ui.run(
    title='Loan Calculator',
    host='0.0.0.0',
    port=int(os.environ.get('PORT', 8080)),
    reload=False,
)

