from PS_Templates import *
from template_parameters import *
# from PS_SlurmRun import *

pst= PS_Template()

# if no job list is given, run all ids from the csv file
if not slurm_job_list:
    slurm_job_list= pst.pst_df.index.tolist()
    
# stop early if the job list contains ids that are not in the csv file
missing_ids= set(slurm_job_list) - set(pst.pst_df.index)
if missing_ids:
    raise SystemExit(f"ids {sorted(missing_ids)} are not in {pst.params_csv_fn}")

# otherwise build templates for each job
for job_id in slurm_job_list:
    print(job_id)
    pst.build_all_templates(id=job_id,job_list=slurm_job_list)

pst.build_new_slurm_templates(slurm_job_list)






