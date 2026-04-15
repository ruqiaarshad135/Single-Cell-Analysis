import scanpy as sc

def run_pipeline():
    print("Loading dataset...")
    adata = sc.datasets.pbmc3k()

    print("Preprocessing...")
    sc.pp.filter_cells(adata, min_genes=200)
    sc.pp.filter_genes(adata, min_cells=3)

    adata.var['mt'] = adata.var_names.str.startswith('MT-')
    sc.pp.calculate_qc_metrics(adata, qc_vars=['mt'], inplace=True)

    print("Normalization...")
    sc.pp.normalize_total(adata, target_sum=1e4)
    sc.pp.log1p(adata)

    print("Feature selection...")
    sc.pp.highly_variable_genes(adata, n_top_genes=2000)

    print("Scaling...")
    sc.pp.scale(adata, max_value=10)

    print("Dimensionality reduction...")
    sc.tl.pca(adata)
    sc.pp.neighbors(adata)
    sc.tl.umap(adata)

    print("Clustering...")
    sc.tl.leiden(adata)

    print("Saving results...")
    sc.pl.umap(adata, color=['leiden'], save='_clusters.png')

    print("Done!")

if __name__ == "__main__":
    run_pipeline()
