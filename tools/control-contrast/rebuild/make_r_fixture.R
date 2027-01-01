# Reference values from edgeR and limma for tests/test_against_r.py.
#   Rscript make_r_fixture.R ../tests/r_reference
# Written with R 4.5.3, limma 3.68.5, edgeR 4.10.7.
suppressMessages({library(limma); library(edgeR)})
dir <- commandArgs(TRUE)[1]
counts <- as.matrix(read.csv(file.path(dir, "counts.csv"), row.names = 1))
design <- as.matrix(read.csv(file.path(dir, "design.csv")))
put <- function(x, name) write.csv(format(x, digits = 17, scientific = TRUE, trim = TRUE),
                                   file.path(dir, name), quote = FALSE, row.names = FALSE)
factors <- calcNormFactors(counts)
put(data.frame(tmm = factors), "tmm.csv")
y <- log2(t(t(counts) / (colSums(counts) * factors)) * 1e6 + 1)
paired <- y[, seq(2, ncol(y), 2)] - y[, seq(1, ncol(y), 2)]
test <- function(d, coef) {
  fit <- eBayes(lmFit(paired, d))
  top <- topTable(fit, coef = coef, number = Inf, sort.by = "none", confint = TRUE)
  put(data.frame(log2FC = top$logFC, ci_low = top$CI.L, ci_high = top$CI.R, t = top$t, p = top$P.Value, fdr = top$adj.P.Val),
      sprintf("limma_%s.csv", if (coef == 1) "one_arm" else if (ncol(d) == 2) "two_arms" else "two_arms_covariates"))
}
test(design[, 1, drop = FALSE], 1)
test(design[, 1:2], 2)
test(design, 2)
