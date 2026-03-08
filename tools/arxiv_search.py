import arxiv
from utils.logger import log
from typing import List, Dict, Any


class ArxivSearchTool:
    """Search academic papers on Arxiv"""
    
    def __init__(self):
        self.client = arxiv.Client()
    
    def search(self, query: str, max_results: int = 10) -> List[Dict[str, Any]]:
        """
        Search Arxiv for research papers
        
        Args:
            query: Search query
            max_results: Maximum number of results
            
        Returns:
            List of paper metadata
        """
        try:
            log.info(f"Searching Arxiv for: {query}")
            
            search = arxiv.Search(
                query=query,
                max_results=max_results,
                sort_by=arxiv.SortCriterion.Relevance
            )
            
            results = []
            for paper in self.client.results(search):
                results.append({
                    'title': paper.title,
                    'authors': [author.name for author in paper.authors],
                    'summary': paper.summary,
                    'published': paper.published.strftime('%Y-%m-%d'),
                    'pdf_url': paper.pdf_url,
                    'entry_id': paper.entry_id,
                    'categories': paper.categories
                })
            
            log.info(f"Found {len(results)} papers")
            return results
            
        except Exception as e:
            log.error(f"Arxiv search error: {e}")
            return []
    
    def download_paper(self, paper_url: str, filepath: str) -> bool:
        """
        Download paper PDF
        
        Args:
            paper_url: URL to paper
            filepath: Where to save PDF
            
        Returns:
            Success status
        """
        try:
            paper = next(arxiv.Search(id_list=[paper_url.split('/')[-1]]).results())
            paper.download_pdf(filename=filepath)
            log.info(f"Downloaded paper to {filepath}")
            return True
        except Exception as e:
            log.error(f"Paper download error: {e}")
            return False


# Global instance
arxiv_search_tool = ArxivSearchTool()
