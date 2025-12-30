"""
PDF Export Script for SmartRecruit AI Pro Presentation
Converts all HTML slides to a single PDF document
"""

import os
import sys

def check_and_install_dependencies():
    """Check if required packages are installed, if not, install them"""
    required_packages = {
        'weasyprint': 'weasyprint',
        'pypdf': 'pypdf'
    }
    
    missing_packages = []
    
    for package, pip_name in required_packages.items():
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(pip_name)
    
    if missing_packages:
        print("📦 Installing required packages...")
        print(f"   Packages needed: {', '.join(missing_packages)}\n")
        
        import subprocess
        for package in missing_packages:
            print(f"   Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        
        print("\n✅ All packages installed successfully!\n")

def create_pdf():
    """Generate PDF from HTML slides"""
    try:
        from weasyprint import HTML, CSS
        from pypdf import PdfWriter, PdfReader
        import io
        
        print("🎨 SmartRecruit AI Pro - PDF Export Tool")
        print("=" * 50)
        
        # Get the directory where the script is located
        script_dir = os.path.dirname(os.path.abspath(__file__))
        
        # Define slide files in order
        slides = [
            'slide1.html',
            'slide2.html',
            'slide3.html',
            'slide4.html',
            'slide5.html',
            'slide6.html'
        ]
        
        # Output PDF filename
        output_pdf = os.path.join(script_dir, 'SmartRecruit_AI_Pro_Presentation.pdf')
        
        print(f"\n📁 Working directory: {script_dir}")
        print(f"📄 Output file: {output_pdf}\n")
        
        # Create a PDF writer
        pdf_writer = PdfWriter()
        
        # Custom CSS for PDF rendering
        pdf_css = CSS(string='''
            @page {
                size: 1280px 720px;
                margin: 0;
            }
            body {
                margin: 0;
                padding: 0;
            }
        ''')
        
        # Process each slide
        for i, slide_file in enumerate(slides, 1):
            slide_path = os.path.join(script_dir, slide_file)
            
            if not os.path.exists(slide_path):
                print(f"⚠️  Warning: {slide_file} not found, skipping...")
                continue
            
            print(f"🔄 Processing Slide {i}/6: {slide_file}...")
            
            try:
                # Convert HTML to PDF
                html = HTML(filename=slide_path)
                pdf_bytes = html.write_pdf(stylesheets=[pdf_css])
                
                # Read the PDF bytes
                pdf_reader = PdfReader(io.BytesIO(pdf_bytes))
                
                # Add all pages from this slide to the writer
                for page in pdf_reader.pages:
                    pdf_writer.add_page(page)
                
                print(f"   ✅ Slide {i} added successfully")
                
            except Exception as e:
                print(f"   ❌ Error processing {slide_file}: {str(e)}")
                continue
        
        # Write the combined PDF
        if len(pdf_writer.pages) > 0:
            with open(output_pdf, 'wb') as output_file:
                pdf_writer.write(output_file)
            
            print(f"\n🎉 SUCCESS! PDF created successfully!")
            print(f"📊 Total slides: {len(pdf_writer.pages)}")
            print(f"💾 File saved to: {output_pdf}")
            print(f"📏 File size: {os.path.getsize(output_pdf) / 1024:.2f} KB")
            print("\n✨ Your presentation is ready for export!")
        else:
            print("\n❌ Error: No slides were successfully processed")
            return False
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error creating PDF: {str(e)}")
        print("\nTroubleshooting tips:")
        print("1. Make sure all slide HTML files are in the same directory")
        print("2. Check that you have internet connection (for loading CDN resources)")
        print("3. Try running the script with administrator privileges")
        return False

if __name__ == "__main__":
    print("\n" + "="*50)
    print("  SmartRecruit AI Pro - PDF Export Tool")
    print("  IBM SkillsBuild Winter Certification")
    print("="*50 + "\n")
    
    # Check and install dependencies
    check_and_install_dependencies()
    
    # Create the PDF
    success = create_pdf()
    
    if success:
        print("\n" + "="*50)
        print("  Export Complete! 🎊")
        print("="*50 + "\n")
    else:
        print("\n" + "="*50)
        print("  Export Failed ❌")
        print("="*50 + "\n")
        sys.exit(1)
