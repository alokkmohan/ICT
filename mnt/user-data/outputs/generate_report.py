#!/usr/bin/env python3
"""
ICT Lab Usage Report Generator - Enhanced Version
Automatically detects and processes Excel files with any name pattern
Handles files like: exported_Data31-12-2025-03_29_16.xlsx
"""

import pandas as pd
import numpy as np
import re
import os
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
import matplotlib.pyplot as plt
import seaborn as sns

class ICTReportGenerator:
    def __init__(self, input_file):
        self.input_file = input_file
        self.df = None
        self.district_summary = None
        self.report_date = datetime.now().strftime("%d-%b-%Y")
        # Extract date from filename if present
        self.extract_date_from_filename()
        
    def extract_date_from_filename(self):
        """Try to extract date from filename like exported_Data31-12-2025-03_29_16.xlsx"""
        filename = os.path.basename(self.input_file)
        # Pattern: DD-MM-YYYY
        date_pattern = r'(\d{2})-(\d{2})-(\d{4})'
        match = re.search(date_pattern, filename)
        if match:
            day, month, year = match.groups()
            try:
                file_date = datetime(int(year), int(month), int(day))
                self.report_date = file_date.strftime("%d-%b-%Y")
                print(f"📅 Detected data date from filename: {self.report_date}")
            except:
                pass
        
    def time_to_hours(self, time_str):
        """Convert time string to hours"""
        if pd.isna(time_str) or time_str == '0 Seconds':
            return 0
        hours = 0
        hours_match = re.search(r'(\d+)\s*Hours?', str(time_str))
        mins_match = re.search(r'(\d+)\s*Minutes?', str(time_str))
        secs_match = re.search(r'(\d+)\s*Seconds?', str(time_str))
        if hours_match:
            hours += int(hours_match.group(1))
        if mins_match:
            hours += int(mins_match.group(1)) / 60
        if secs_match:
            hours += int(secs_match.group(1)) / 3600
        return round(hours, 2)
    
    def load_data(self):
        """Load and process the input Excel file"""
        print(f"📂 Loading data from: {os.path.basename(self.input_file)}")
        self.df = pd.read_excel(self.input_file)
        
        # Validate required columns
        required_cols = ['District', 'Block', 'School Name', 'Total Module', 'Total Time Spent']
        missing_cols = [col for col in required_cols if col not in self.df.columns]
        
        if missing_cols:
            print(f"❌ Error: Missing required columns: {missing_cols}")
            print(f"   Available columns: {self.df.columns.tolist()}")
            return False
        
        # Convert time to hours
        self.df['Time_Hours'] = self.df['Total Time Spent'].apply(self.time_to_hours)
        
        # Create district summary
        self.district_summary = self.df.groupby('District').agg({
            'School Name': 'count',
            'Total Module': 'sum',
            'Time_Hours': 'sum'
        }).rename(columns={'School Name': 'Total_Schools'})
        
        self.district_summary['Zero_Usage'] = self.df.groupby('District').apply(
            lambda x: (x['Total Module'] == 0).sum(), include_groups=False
        )
        self.district_summary['Using_Schools'] = (
            self.district_summary['Total_Schools'] - self.district_summary['Zero_Usage']
        )
        self.district_summary['Zero_Usage_Percent'] = (
            self.district_summary['Zero_Usage'] / self.district_summary['Total_Schools'] * 100
        ).round(2)
        self.district_summary = self.district_summary.reset_index()
        self.district_summary = self.district_summary.sort_values('Zero_Usage_Percent', ascending=False)
        
        print(f"✓ Data loaded successfully!")
        print(f"  Total Schools: {len(self.df)}")
        print(f"  Total Districts: {self.df['District'].nunique()}")
        return True
        
    def generate_excel_report(self, output_path):
        """Generate comprehensive Excel report"""
        print(f"\n📊 Generating Excel report...")
        
        wb = Workbook()
        wb.remove(wb.active)
        
        # Styles
        title_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
        title_font = Font(bold=True, size=14, color="FFFFFF")
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_font = Font(bold=True, size=11, color="FFFFFF")
        subheader_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
        subheader_font = Font(bold=True, size=10)
        highlight_red = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
        highlight_green = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
        highlight_yellow = PatternFill(start_color="FFEB9C", end_color="FFEB9C", fill_type="solid")
        border = Border(
            left=Side(style='thin'), right=Side(style='thin'),
            top=Side(style='thin'), bottom=Side(style='thin')
        )
        
        # Statistics
        total_schools = len(self.df)
        used_schools = len(self.df[self.df['Total Module'] > 0])
        not_used_schools = len(self.df[self.df['Total Module'] == 0])
        total_hours = self.df['Time_Hours'].sum()
        total_modules = self.df['Total Module'].sum()
        
        # Sheet 1: Executive Summary
        ws1 = wb.create_sheet("Executive Summary")
        ws1.column_dimensions['A'].width = 40
        ws1.column_dimensions['B'].width = 25
        
        ws1.append([f"ICT LAB USAGE REPORT - {self.report_date}"])
        ws1.merge_cells('A1:B1')
        ws1['A1'].fill = title_fill
        ws1['A1'].font = title_font
        ws1['A1'].alignment = Alignment(horizontal='center')
        
        ws1.append([f"Source File: {os.path.basename(self.input_file)}"])
        ws1.merge_cells('A2:B2')
        ws1['A2'].alignment = Alignment(horizontal='center')
        ws1['A2'].font = Font(italic=True, size=9)
        
        ws1.append([])
        ws1.append(["OVERALL STATISTICS", ""])
        ws1.merge_cells('A4:B4')
        ws1['A4'].fill = subheader_fill
        ws1['A4'].font = subheader_font
        
        summary_data = [
            ["Total Schools with ICT Labs", total_schools],
            ["Schools Using ICT Labs", f"{used_schools} ({used_schools/total_schools*100:.1f}%)"],
            ["Schools with Zero Usage", f"{not_used_schools} ({not_used_schools/total_schools*100:.1f}%)"],
            ["Total Hours of Usage", f"{total_hours:,.2f} hours"],
            ["Total Modules Completed", f"{total_modules:,}"],
            ["Average Usage per School", f"{total_hours/total_schools:.2f} hours"],
            ["Average Modules per School", f"{total_modules/total_schools:.2f}"],
        ]
        
        for row in summary_data:
            ws1.append(row)
        
        for row in ws1['A5':'B11']:
            for cell in row:
                cell.border = border
        
        # Usage Distribution by Time
        ws1.append([])
        ws1.append(["USAGE DISTRIBUTION BY TIME", ""])
        ws1.merge_cells(f'A{ws1.max_row}:B{ws1.max_row}')
        ws1[f'A{ws1.max_row}'].fill = subheader_fill
        ws1[f'A{ws1.max_row}'].font = subheader_font
        
        usage_dist_data = [
            ["0 Hours (No Usage)", len(self.df[self.df['Time_Hours'] == 0])],
            ["Less than 1 Hour", len(self.df[(self.df['Time_Hours'] > 0) & (self.df['Time_Hours'] < 1)])],
            ["1-2 Hours", len(self.df[(self.df['Time_Hours'] >= 1) & (self.df['Time_Hours'] < 2)])],
            ["2-5 Hours", len(self.df[(self.df['Time_Hours'] >= 2) & (self.df['Time_Hours'] <= 5)])],
            ["5-10 Hours", len(self.df[(self.df['Time_Hours'] > 5) & (self.df['Time_Hours'] <= 10)])],
            ["More than 10 Hours", len(self.df[self.df['Time_Hours'] > 10])],
        ]
        
        start_row = ws1.max_row + 1
        for cat, count in usage_dist_data:
            ws1.append([cat, f"{count} ({count/total_schools*100:.1f}%)"])
        
        for row in ws1[f'A{start_row}':f'B{ws1.max_row}']:
            for cell in row:
                cell.border = border
        
        # Key Insights
        ws1.append([])
        ws1.append(["KEY INSIGHTS", ""])
        ws1.merge_cells(f'A{ws1.max_row}:B{ws1.max_row}')
        ws1[f'A{ws1.max_row}'].fill = subheader_fill
        ws1[f'A{ws1.max_row}'].font = subheader_font
        
        # Calculate key insights
        zero_usage_districts = len(self.district_summary[
            self.district_summary['Zero_Usage_Percent'] == 100
        ])
        top_hours_district = self.district_summary.nlargest(1, 'Time_Hours').iloc[0]
        top_modules_district = self.district_summary.nlargest(1, 'Total Module').iloc[0]
        
        insights_data = [
            ["Districts with 100% Zero Usage", zero_usage_districts],
            ["Top District by Usage Hours", f"{top_hours_district['District']} ({top_hours_district['Time_Hours']:.1f}h)"],
            ["Top District by Modules", f"{top_modules_district['District']} ({int(top_modules_district['Total Module'])} modules)"],
        ]
        
        start_row = ws1.max_row + 1
        for row in insights_data:
            ws1.append(row)
        
        for row in ws1[f'A{start_row}':f'B{ws1.max_row}']:
            for cell in row:
                cell.border = border
        
        # Sheet 2: District-wise Summary
        ws2 = wb.create_sheet("District-wise Summary")
        ws2.append(["DISTRICT-WISE ICT LAB USAGE SUMMARY"])
        ws2.merge_cells('A1:G1')
        ws2['A1'].fill = title_fill
        ws2['A1'].font = title_font
        ws2['A1'].alignment = Alignment(horizontal='center')
        
        ws2.append([])
        ws2.append(["District", "Total Schools", "Zero Usage", "Using", "Zero %", "Modules", "Hours"])
        
        for cell in ws2[3]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', wrap_text=True)
            cell.border = border
        
        for idx, (_, row) in enumerate(self.district_summary.iterrows(), 4):
            ws2.append([
                row['District'],
                int(row['Total_Schools']),
                int(row['Zero_Usage']),
                int(row['Using_Schools']),
                f"{row['Zero_Usage_Percent']}%",
                int(row['Total Module']),
                f"{row['Time_Hours']:.2f}"
            ])
            
            if row['Zero_Usage_Percent'] == 100:
                for cell in ws2[idx]:
                    cell.fill = highlight_red
            elif row['Zero_Usage_Percent'] >= 75:
                for cell in ws2[idx]:
                    cell.fill = highlight_yellow
            elif row['Zero_Usage_Percent'] == 0:
                for cell in ws2[idx]:
                    cell.fill = highlight_green
        
        for col in ['A', 'B', 'C', 'D', 'E', 'F', 'G']:
            ws2.column_dimensions[col].width = 20
        
        for row in ws2[f'A4':f'G{ws2.max_row}']:
            for cell in row:
                cell.border = border
                cell.alignment = Alignment(horizontal='center')
        
        # Sheet 3: Top Performers
        ws3 = wb.create_sheet("Top 50 Schools")
        schools_top = self.df.nlargest(50, 'Total Module')
        
        ws3.append(["TOP 50 SCHOOLS BY MODULE COMPLETION"])
        ws3.merge_cells('A1:F1')
        ws3['A1'].fill = title_fill
        ws3['A1'].font = title_font
        ws3['A1'].alignment = Alignment(horizontal='center')
        
        ws3.append([])
        ws3.append(["Rank", "District", "Block", "School Name", "Modules", "Hours"])
        
        for cell in ws3[3]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center')
            cell.border = border
        
        for idx, (_, row) in enumerate(schools_top.iterrows(), 1):
            ws3.append([
                idx,
                row['District'],
                row['Block'],
                row['School Name'],
                int(row['Total Module']),
                f"{row['Time_Hours']:.2f}"
            ])
        
        ws3.column_dimensions['A'].width = 8
        ws3.column_dimensions['B'].width = 20
        ws3.column_dimensions['C'].width = 25
        ws3.column_dimensions['D'].width = 45
        ws3.column_dimensions['E'].width = 12
        ws3.column_dimensions['F'].width = 12
        
        for row in ws3[f'A4':f'F{ws3.max_row}']:
            for cell in row:
                cell.border = border
                if cell.column in [1, 5, 6]:
                    cell.alignment = Alignment(horizontal='center')
        
        # Sheet 4: Zero Usage Schools
        ws4 = wb.create_sheet("Zero Usage Schools")
        zero_schools = self.df[self.df['Total Module'] == 0].sort_values(['District', 'School Name'])
        
        ws4.append(["SCHOOLS WITH ZERO ICT LAB USAGE"])
        ws4.merge_cells('A1:D1')
        ws4['A1'].fill = PatternFill(start_color="C00000", end_color="C00000", fill_type="solid")
        ws4['A1'].font = Font(bold=True, size=14, color="FFFFFF")
        ws4['A1'].alignment = Alignment(horizontal='center')
        
        ws4.append([f"Total: {len(zero_schools)} Schools"])
        ws4.merge_cells('A2:D2')
        ws4['A2'].alignment = Alignment(horizontal='center')
        
        ws4.append([])
        ws4.append(["Sr No", "District", "Block", "School Name"])
        
        for cell in ws4[4]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center')
            cell.border = border
        
        for idx, (_, row) in enumerate(zero_schools.iterrows(), 1):
            ws4.append([idx, row['District'], row['Block'], row['School Name']])
        
        ws4.column_dimensions['A'].width = 8
        ws4.column_dimensions['B'].width = 25
        ws4.column_dimensions['C'].width = 30
        ws4.column_dimensions['D'].width = 50
        
        for row in ws4[f'A5':f'D{ws4.max_row}']:
            for cell in row:
                cell.border = border
                if cell.column == 1:
                    cell.alignment = Alignment(horizontal='center')
        
        # Save workbook
        wb.save(output_path)
        print(f"✓ Excel report saved: {os.path.basename(output_path)}")
    
    def generate_visualization(self, output_path):
        """Generate visualization dashboard"""
        print(f"\n📈 Generating visualization...")
        
        total_schools = len(self.df)
        used_schools = len(self.df[self.df['Total Module'] > 0])
        not_used_schools = len(self.df[self.df['Total Module'] == 0])
        
        fig = plt.figure(figsize=(16, 10))
        
        # 1. Usage Pie Chart
        ax1 = plt.subplot(2, 3, 1)
        sizes = [used_schools, not_used_schools]
        labels = [f'Using\n{used_schools}\n({used_schools/total_schools*100:.1f}%)', 
                  f'Zero\n{not_used_schools}\n({not_used_schools/total_schools*100:.1f}%)']
        colors = ['#27AE60', '#E74C3C']
        ax1.pie(sizes, labels=labels, colors=colors, autopct='', startangle=90,
                textprops={'fontsize': 11, 'weight': 'bold'})
        ax1.set_title(f'Overall Usage\nTotal: {total_schools} Schools', fontsize=13, fontweight='bold')
        
        # 2. Top 15 Districts by Modules
        ax2 = plt.subplot(2, 3, 2)
        top15 = self.district_summary.nlargest(15, 'Total Module').sort_values('Total Module')
        ax2.barh(range(len(top15)), top15['Total Module'], color='#3498DB')
        ax2.set_yticks(range(len(top15)))
        ax2.set_yticklabels(top15['District'], fontsize=9)
        ax2.set_xlabel('Modules', fontsize=11, fontweight='bold')
        ax2.set_title('Top 15 Districts by Modules', fontsize=13, fontweight='bold')
        ax2.grid(axis='x', alpha=0.3)
        
        # 3. Usage Distribution
        ax3 = plt.subplot(2, 3, 3)
        ranges = ['0', '1-5', '5-10', '10-20', '>20']
        counts = [
            len(self.df[self.df['Time_Hours'] == 0]),
            len(self.df[(self.df['Time_Hours'] > 0) & (self.df['Time_Hours'] <= 5)]),
            len(self.df[(self.df['Time_Hours'] > 5) & (self.df['Time_Hours'] <= 10)]),
            len(self.df[(self.df['Time_Hours'] > 10) & (self.df['Time_Hours'] <= 20)]),
            len(self.df[self.df['Time_Hours'] > 20])
        ]
        bars = ax3.bar(ranges, counts, color=['#E74C3C', '#E67E22', '#F39C12', '#2ECC71', '#27AE60'])
        ax3.set_ylabel('Schools', fontsize=11, fontweight='bold')
        ax3.set_xlabel('Hours', fontsize=11, fontweight='bold')
        ax3.set_title('Usage Distribution by Hours', fontsize=13, fontweight='bold')
        for bar in bars:
            height = bar.get_height()
            ax3.text(bar.get_x() + bar.get_width()/2., height, f'{int(height)}',
                     ha='center', va='bottom', fontsize=9, fontweight='bold')
        
        # 4. Districts with 100% Zero
        ax4 = plt.subplot(2, 3, 4)
        zero_dists = self.district_summary[
            self.district_summary['Zero_Usage_Percent'] == 100
        ].nlargest(15, 'Total_Schools')
        if len(zero_dists) > 0:
            ax4.barh(range(len(zero_dists)), zero_dists['Total_Schools'], color='#E74C3C')
            ax4.set_yticks(range(len(zero_dists)))
            ax4.set_yticklabels(zero_dists['District'], fontsize=9)
            ax4.set_xlabel('Schools', fontsize=11, fontweight='bold')
            ax4.set_title('Districts with 100% Zero Usage', fontsize=13, fontweight='bold')
        else:
            ax4.text(0.5, 0.5, 'No districts with\n100% zero usage!', 
                     ha='center', va='center', fontsize=14, fontweight='bold', color='green')
            ax4.set_title('Excellent Progress!', fontsize=13, fontweight='bold')
        
        # 5. Top Districts by Hours
        ax5 = plt.subplot(2, 3, 5)
        top15_hrs = self.district_summary.nlargest(15, 'Time_Hours').sort_values('Time_Hours')
        ax5.barh(range(len(top15_hrs)), top15_hrs['Time_Hours'], color='#E67E22')
        ax5.set_yticks(range(len(top15_hrs)))
        ax5.set_yticklabels(top15_hrs['District'], fontsize=9)
        ax5.set_xlabel('Hours', fontsize=11, fontweight='bold')
        ax5.set_title('Top 15 Districts by Hours', fontsize=13, fontweight='bold')
        ax5.grid(axis='x', alpha=0.3)
        
        # 6. Module Distribution
        ax6 = plt.subplot(2, 3, 6)
        mod_ranges = ['0', '1-50', '51-100', '101-200', '>200']
        mod_counts = [
            len(self.df[self.df['Total Module'] == 0]),
            len(self.df[(self.df['Total Module'] > 0) & (self.df['Total Module'] <= 50)]),
            len(self.df[(self.df['Total Module'] > 50) & (self.df['Total Module'] <= 100)]),
            len(self.df[(self.df['Total Module'] > 100) & (self.df['Total Module'] <= 200)]),
            len(self.df[self.df['Total Module'] > 200])
        ]
        bars = ax6.bar(mod_ranges, mod_counts, 
                       color=['#E74C3C', '#E67E22', '#F39C12', '#2ECC71', '#27AE60'])
        ax6.set_ylabel('Schools', fontsize=11, fontweight='bold')
        ax6.set_xlabel('Modules', fontsize=11, fontweight='bold')
        ax6.set_title('Module Completion Distribution', fontsize=13, fontweight='bold')
        for bar in bars:
            height = bar.get_height()
            ax6.text(bar.get_x() + bar.get_width()/2., height, f'{int(height)}',
                     ha='center', va='bottom', fontsize=9, fontweight='bold')
        
        plt.suptitle(f'ICT Lab Usage Dashboard - {self.report_date}', 
                    fontsize=16, fontweight='bold', y=0.98)
        plt.tight_layout(rect=[0, 0, 1, 0.97])
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"✓ Visualization saved: {os.path.basename(output_path)}")
        plt.close()
    
    def print_summary(self):
        """Print summary statistics to console"""
        print(f"\n{'='*80}")
        print(f"ICT LAB USAGE SUMMARY - {self.report_date}")
        print(f"{'='*80}\n")
        
        total_schools = len(self.df)
        used_schools = len(self.df[self.df['Total Module'] > 0])
        not_used_schools = len(self.df[self.df['Total Module'] == 0])
        total_modules = self.df['Total Module'].sum()
        total_hours = self.df['Time_Hours'].sum()
        
        print(f"📊 Overall Statistics:")
        print(f"  Total Schools: {total_schools}")
        print(f"  Schools Using: {used_schools} ({used_schools/total_schools*100:.1f}%)")
        print(f"  Zero Usage: {not_used_schools} ({not_used_schools/total_schools*100:.1f}%)")
        print(f"  Total Modules: {total_modules:,}")
        print(f"  Total Hours: {total_hours:,.2f}")
        print(f"  Avg per School: {total_hours/total_schools:.2f} hours\n")
        
        print(f"🏆 Top 5 Districts:")
        top5 = self.district_summary.nlargest(5, 'Total Module')
        for idx, (_, row) in enumerate(top5.iterrows(), 1):
            print(f"  {idx}. {row['District']:25s} - {int(row['Total Module']):>5,} modules")
        
        print(f"\n{'='*80}\n")
    
    def generate_all_reports(self, output_dir='output'):
        """Generate all reports"""
        if not self.load_data():
            return False
            
        os.makedirs(output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        excel_file = os.path.join(output_dir, f'ICT_Report_{timestamp}.xlsx')
        viz_file = os.path.join(output_dir, f'ICT_Dashboard_{timestamp}.png')
        
        self.print_summary()
        self.generate_excel_report(excel_file)
        self.generate_visualization(viz_file)
        
        print(f"\n✅ All reports generated successfully!")
        print(f"   📊 Excel: {excel_file}")
        print(f"   📈 Dashboard: {viz_file}\n")
        return True


def main():
    """Main function"""
    import sys
    
    print("\n" + "="*80)
    print("ICT LAB USAGE REPORT GENERATOR - Enhanced Version")
    print("Handles any Excel filename pattern (e.g., exported_Data31-12-2025-03_29_16.xlsx)")
    print("="*80 + "\n")
    
    # Check for input file
    input_dir = 'input'
    if not os.path.exists(input_dir):
        os.makedirs(input_dir)
        print(f"⚠️  Created 'input' directory")
        print(f"   Please place your Excel file in the '{input_dir}' folder and run again.")
        print(f"   File can have any name!\n")
        return
    
    # Find Excel files (including any name pattern, excluding temp files)
    excel_files = [f for f in os.listdir(input_dir) 
                   if f.endswith(('.xlsx', '.xls')) and not f.startswith('~')]
    
    if not excel_files:
        print(f"⚠️  No Excel files found in '{input_dir}' directory")
        print(f"   Please place your Excel file there and run again.")
        print(f"   File can have any name (e.g., exported_Data31-12-2025-03_29_16.xlsx)\n")
        return
    
    # Sort by modification time (newest first)
    excel_files.sort(key=lambda x: os.path.getmtime(os.path.join(input_dir, x)), reverse=True)
    
    if len(excel_files) == 1:
        input_file = os.path.join(input_dir, excel_files[0])
        print(f"📂 Found Excel file: {excel_files[0]}")
    else:
        print(f"📂 Found {len(excel_files)} Excel files (sorted by newest first):\n")
        for idx, file in enumerate(excel_files, 1):
            file_time = datetime.fromtimestamp(
                os.path.getmtime(os.path.join(input_dir, file))
            ).strftime('%Y-%m-%d %H:%M:%S')
            file_size = os.path.getsize(os.path.join(input_dir, file)) / 1024
            print(f"  {idx}. {file}")
            print(f"     Modified: {file_time} | Size: {file_size:.1f} KB")
        
        print("\n💡 Tip: Press Enter to use the newest file (option 1)")
        choice = input("\nEnter number (or press Enter for newest): ").strip()
        
        try:
            if choice == "":
                idx = 0
                print(f"   Using newest file: {excel_files[0]}")
            else:
                idx = int(choice) - 1
            input_file = os.path.join(input_dir, excel_files[idx])
        except:
            print("❌ Invalid selection!")
            return
    
    print()
    
    # Generate reports
    generator = ICTReportGenerator(input_file)
    if generator.generate_all_reports():
        print("🎉 Success! Check the 'output' folder for your reports.")
    else:
        print("❌ Report generation failed. Please check the error messages above.")


if __name__ == "__main__":
    main()
