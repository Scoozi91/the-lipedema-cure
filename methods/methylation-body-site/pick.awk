BEGIN{while((getline l < W)>0) w[l]=1; FS="\t"} {k=$1; gsub(/"/,"",k)} /^!Sample_(title|geo_accession|characteristics)/||/^"?ID_REF/||NR==1||(k in w){print}
