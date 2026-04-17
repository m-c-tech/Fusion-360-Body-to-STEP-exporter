import adsk.core, adsk.fusion, traceback

def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui  = app.userInterface

        # Get the active design.
        design = app.activeProduct
        if not design:
            ui.messageBox('No active Fusion design', 'Export Error')
            return

        # Ask user for the directory to save the STEP files.
        dlg = ui.createFolderDialog()
        dlg.title = 'Select Folder to Save STEP Files'
        if dlg.showDialog() != adsk.core.DialogResults.DialogOK:
            return
        
        folder = dlg.folder

        # Collect all bodies from the root component and all occurrences.
        # Store as tuples of (body, filename_base)
        all_bodies = []
        
        # Get bodies in the root component
        for body in design.rootComponent.bRepBodies:
            if body.isVisible:
                all_bodies.append((body, body.name))
                
        # Get bodies in subcomponents via occurrences (which handles assembly positions)
        for occ in design.rootComponent.allOccurrences:
            if occ.isVisible:
                # occ.bRepBodies returns proxies, so the geometry is in global assembly coordinates
                for body in occ.bRepBodies:
                    if body.isVisible:
                        # Combine occ name and body name (e.g. "Bracket:1_Body1")
                        # since users often name the component but leave the body named "Body1"
                        base_name = f"{occ.name}_{body.name}"
                        all_bodies.append((body, base_name))

        if not all_bodies:
            ui.messageBox('No visible bodies found in the active design.', 'Export Error')
            return

        # Export each body as its own STEP file
        progress = ui.createProgressDialog()
        progress.cancelButtonText = 'Cancel'
        progress.isBackgroundTranslucent = False
        progress.show('Exporting STEP Files', 'Exporting: %v of %m', 0, len(all_bodies), 1)

        tbrm = adsk.fusion.TemporaryBRepManager.get()
        exported = 0
        
        for i, (body, base_name) in enumerate(all_bodies):
            if progress.wasCancelled:
                break

            progress.message = 'Exporting: {}'.format(base_name)
            progress.progressValue = i

            # Build a safe filename
            safe_name = base_name.replace('/', '_').replace('\\', '_').replace(':', '_')
            filename = folder + '/' + safe_name + '.step'

            # Create a temporary document (visible, as invisible is not yet supported by the API)
            tmp_doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType, True)
            tmp_design = tmp_doc.products.itemByProductType('DesignProductType')
            tmp_design.designType = adsk.fusion.DesignTypes.DirectDesignType
            tmp_comp = tmp_design.rootComponent

            try:
                # Copy the body geometry (evaluates proxies to global positions)
                tmp_body = tbrm.copy(body)
                # Add into the temporary direct design
                tmp_comp.bRepBodies.add(tmp_body)

                # Export the temporary document
                stepExportOptions = tmp_design.exportManager.createSTEPExportOptions(filename)
                tmp_design.exportManager.execute(stepExportOptions)
                exported += 1
            finally:
                # Always close the temp document without saving
                tmp_doc.close(False)

        progress.hide()

        if progress.wasCancelled:
            ui.messageBox('Export cancelled.\n{} of {} body file(s) saved.'.format(exported, len(all_bodies)))
        else:
            ui.messageBox('Export completed successfully!\n{} body file(s) saved.'.format(exported))

    except:
        if ui:
            ui.messageBox('Failed:\n{}'.format(traceback.format_exc()))