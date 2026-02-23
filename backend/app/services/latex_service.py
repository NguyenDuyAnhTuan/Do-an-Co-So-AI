"""
LaTeX Service - Compile LaTeX to PDF
"""
import subprocess
import os
import shutil
from pathlib import Path
from typing import Optional, Tuple
from app.core.config import settings
from app.utils.logger import logger


class LaTeXService:
    """Service for compiling LaTeX to PDF"""
    
    def __init__(self):
        self.latex_dir = Path(settings.LATEX_OUTPUT_DIR)
        self.pdf_dir = Path(settings.PDF_OUTPUT_DIR)
        
        # Create directories if not exist
        self.latex_dir.mkdir(parents=True, exist_ok=True)
        self.pdf_dir.mkdir(parents=True, exist_ok=True)
        
        # Check if pdflatex is available
        self.pdflatex_available = self._check_pdflatex()
    
    def _check_pdflatex(self) -> bool:
        """Check if pdflatex is installed"""
        try:
            result = subprocess.run(
                ["pdflatex", "--version"],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                logger.info("pdflatex is available")
                return True
            else:
                logger.warning("pdflatex is not available")
                return False
        except Exception as e:
            logger.warning(f"pdflatex check failed: {str(e)}")
            return False
    
    def save_latex_file(self, latex_code: str, filename: str) -> str:
        """
        Save LaTeX code to file
        
        Args:
            latex_code: LaTeX content
            filename: File name (without extension)
        
        Returns:
            Full path to saved .tex file
        """
        try:
            # Ensure .tex extension
            if not filename.endswith('.tex'):
                filename = f"{filename}.tex"
            
            tex_path = self.latex_dir / filename
            
            with open(tex_path, 'w', encoding='utf-8') as f:
                f.write(latex_code)
            
            logger.info(f"Saved LaTeX file: {tex_path}")
            return str(tex_path)
        
        except Exception as e:
            logger.error(f"Error saving LaTeX file: {str(e)}")
            raise
    
    def compile_to_pdf(
        self,
        tex_file: str,
        output_name: Optional[str] = None
    ) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Compile LaTeX file to PDF
        
        Args:
            tex_file: Path to .tex file
            output_name: Output PDF name (default: same as tex file)
        
        Returns:
            Tuple of (success, pdf_path, error_message)
        """
        if not self.pdflatex_available:
            return False, None, "pdflatex is not installed. Please install TeX Live or MiKTeX."
        
        try:
            tex_path = Path(tex_file)
            if not tex_path.exists():
                return False, None, f"LaTeX file not found: {tex_file}"
            
            # Run pdflatex twice (for references and TOC)
            for run in range(2):
                result = subprocess.run(
                    [
                        "pdflatex",
                        "-interaction=nonstopmode",
                        "-output-directory", str(self.latex_dir),
                        str(tex_path)
                    ],
                    capture_output=True,
                    text=True,
                    timeout=settings.PDFLATEX_TIMEOUT,
                    cwd=str(self.latex_dir)
                )
                
                if result.returncode != 0:
                    error_msg = self._parse_latex_error(result.stdout, result.stderr)
                    logger.error(f"pdflatex compilation failed (run {run + 1}): {error_msg}")
                    
                    if run == 1:  # Only return error on second run
                        return False, None, error_msg
            
            # Move PDF to pdf directory
            pdf_filename = tex_path.stem + ".pdf"
            temp_pdf = self.latex_dir / pdf_filename
            
            if output_name and not output_name.endswith('.pdf'):
                output_name = f"{output_name}.pdf"
            
            final_pdf = self.pdf_dir / (output_name or pdf_filename)
            
            if temp_pdf.exists():
                shutil.move(str(temp_pdf), str(final_pdf))
                
                # Clean up auxiliary files
                self._cleanup_aux_files(tex_path.stem)
                
                logger.info(f"PDF compiled successfully: {final_pdf}")
                return True, str(final_pdf), None
            else:
                return False, None, "PDF file was not generated"
        
        except subprocess.TimeoutExpired:
            return False, None, f"LaTeX compilation timeout after {settings.PDFLATEX_TIMEOUT} seconds"
        
        except Exception as e:
            logger.error(f"Error compiling LaTeX: {str(e)}")
            return False, None, str(e)
    
    def _parse_latex_error(self, stdout: str, stderr: str) -> str:
        """Parse LaTeX error messages"""
        # Look for common error patterns
        error_lines = []
        
        for line in stdout.split('\n'):
            if line.startswith('!') or 'Error' in line or 'error' in line:
                error_lines.append(line.strip())
        
        if error_lines:
            return '\n'.join(error_lines[:5])  # Return first 5 error lines
        
        if stderr:
            return stderr[:500]  # Return first 500 chars of stderr
        
        return "Unknown LaTeX compilation error"
    
    def _cleanup_aux_files(self, base_name: str):
        """Clean up auxiliary LaTeX files"""
        aux_extensions = ['.aux', '.log', '.out', '.toc', '.nav', '.snm', '.vrb']
        
        for ext in aux_extensions:
            aux_file = self.latex_dir / f"{base_name}{ext}"
            if aux_file.exists():
                try:
                    aux_file.unlink()
                except Exception as e:
                    logger.warning(f"Failed to delete {aux_file}: {str(e)}")
    
    def compile_from_code(
        self,
        latex_code: str,
        slide_id: int
    ) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Compile LaTeX code directly to PDF
        
        Args:
            latex_code: LaTeX content
            slide_id: Slide ID for filename
        
        Returns:
            Tuple of (success, pdf_path, error_message)
        """
        try:
            # Save LaTeX to file
            filename = f"slide_{slide_id}"
            tex_file = self.save_latex_file(latex_code, filename)
            
            # Compile to PDF
            return self.compile_to_pdf(tex_file, filename)
        
        except Exception as e:
            logger.error(f"Error in compile_from_code: {str(e)}")
            return False, None, str(e)


# Singleton instance
latex_service = LaTeXService()
