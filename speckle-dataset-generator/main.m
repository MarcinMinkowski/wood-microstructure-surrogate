% This function is used to generate large dataset for image distortion
% Author: Bin Chen
% Update: 2024/09/06
close all,
clear,
clc,

img_size = [512,512]; % the image size we read
img_size_scale = [512,512]; % the image size we saved
[x,y]  = ndgrid(1:img_size(1),1:img_size(2));
folder_save = 'dataset'; % folder to save the generated data
mkdir(folder_save);
m = 0;
% sample nubmer = num_dist_map*num_micro_stru
num_dist_map = 1; % Change this to get different size of the dataset
num_micro_stru = 500; % this one is constant

for j = 1:num_dist_map
    % How many initial microstructure, 500
    for i = 1:num_micro_stru

        %% decide how much we scale the orinial image;
        img_size_small = ceil(128+[128,128]*rand(1)); %% crop a small region from the large figure
        %% Distorti hon map
        u_all = zeros(img_size);
        v_all = zeros(img_size);
        


        
        m = m+1;
        for t = 1:1000
            %% you can play with the parameters in k
            x0 = ceil(rand(1)*img_size(1));
            y0 = ceil(rand(1)*img_size(1));
    
            k  = [0.08,0.06,2+rand(1),0.4*(1+rand(1))];
            u = localDistort(x,y,x0,y0,k);
            u_all = u_all+u;
    
            k  = [0.08,0.06,2+rand(1),0.4*(1+rand(1))];
            v = localDistort(y,x,x0,y0,k);
            v_all = u_all+v;
        end
    





        file_name = fullfile("Speckle_img",[num2str(i-1,"%05d"),'.png']);
        img = imread(file_name);
        local_crop(1) = ceil((img_size(1)-img_size_small(1))*rand(1)+img_size_small(1));
        local_crop(2) = ceil((img_size(2)-img_size_small(2))*rand(1)+img_size_small(2));

        img_smaller = img(1:local_crop(1),1:local_crop(2));
        img = imresize(img_smaller,img_size_scale);


        img_bw = double(im2bw(img))*255;
        
        
        %% insert ray cells
        israycell = rand(1)>0.8;
        if israycell
            ycenter = round(img_size(2)*0.2+img_size(2)*0.6*rand(1));
            width = round(5+5*rand(1));
            img_bw(:,ycenter-width:ycenter+width) = 255;



            %%
            v1 = zeros(img_size);
            R = width-1;
            indx = ycenter+(-R:R);
            if length(indx)>2

                v1(:,indx) = ...
                    -(indx-ycenter*ones([img_size(1),length(indx)]));
                v1(:,1:indx(1)-1) = R;
                v1(:,indx(end)+1:end) = -R;
            end
        end

        if israycell
            u_save = u_all;
            v_save = v_all+v1;
            x_interp = x+u_save;
            y_interp = y+v_save;
            
        else
            u_save = u_all;
            v_save = v_all;
            x_interp = x+u_save;
            y_interp = y+v_save;
            
        end

        %% image distortion using interpolation
        F       = scatteredInterpolant(x_interp(:),y_interp(:),img_bw(:),'linear');
        Vq = F(x(:),y(:));
        % imshow(img_bw);

        % figure,
        imInterp = reshape(Vq,img_size(1:2));
        ImgDef  = uint8(imInterp);
        % imshow(ImgDef);
        
        
        %% save data
        file_name_ref = fullfile(folder_save,['Ref_',num2str(m,"%05d"),'.csv']);
        file_name_def = fullfile(folder_save,['Def_',num2str(m,"%05d"),'.csv']);

        file_name_ref_png = fullfile(folder_save,['Ref_',num2str(m,"%05d"),'.png']);
        file_name_def_png = fullfile(folder_save,['Def_',num2str(m,"%05d"),'.png']);

        file_name_distortion_u = fullfile(folder_save,['Distortion_u_',num2str(m,"%05d"),'.csv']);
        file_name_distortion_v = fullfile(folder_save,['Distortion_v_',num2str(m,"%05d"),'.csv']);

        csvwrite(file_name_ref,uint8(img_bw));
        csvwrite(file_name_def,uint8(ImgDef));
        csvwrite(file_name_distortion_u,u_save);
        csvwrite(file_name_distortion_v,v_save);

        imwrite(uint8(img_bw),file_name_ref_png);
        imwrite(uint8(ImgDef),file_name_def_png)
        
    end
end
